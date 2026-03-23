"""
Vector Store Manager
=====================
Handles document ingestion, embedding, and retrieval for
the Indian Cyber Law RAG chatbot.
Implements Hybrid Search: Dense (semantic) + BM25 (keyword).
"""

import os
import sys
from pathlib import Path
from typing import Optional
from loguru import logger
from dotenv import load_dotenv

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi
import numpy as np

load_dotenv()

# ─────────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────────

EMBEDDING_MODEL    = os.getenv("EMBEDDING_MODEL", "BAAI/bge-large-en-v1.5")
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./vectorstore/chroma_db")
COLLECTION_NAME    = os.getenv("CHROMA_COLLECTION_NAME", "indian_cyberlaw")
TOP_K              = int(os.getenv("TOP_K_RETRIEVAL", "6"))
HYBRID_ALPHA       = float(os.getenv("HYBRID_ALPHA", "0.6"))  # 0=BM25 only, 1=dense only
CHUNK_SIZE         = int(os.getenv("CHUNK_SIZE", "512"))
CHUNK_OVERLAP      = int(os.getenv("CHUNK_OVERLAP", "50"))
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.75"))


# ─────────────────────────────────────────────────────────────────
# Vector Store Manager
# ─────────────────────────────────────────────────────────────────

class VectorStoreManager:
    """
    Manages the ChromaDB vector store for Indian Cyber Law documents.
    Provides hybrid search combining dense embeddings and BM25.
    """

    def __init__(self):
        logger.info("Initializing Vector Store Manager...")

        # Load embedding model
        logger.info("Loading embedding model: {}", EMBEDDING_MODEL)
        self.embedding_model = SentenceTransformer(EMBEDDING_MODEL)
        logger.info("Embedding model loaded successfully.")

        # Initialize ChromaDB
        os.makedirs(CHROMA_PERSIST_DIR, exist_ok=True)
        self.chroma_client = chromadb.PersistentClient(
            path=CHROMA_PERSIST_DIR,
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.chroma_client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"}
        )
        logger.info("ChromaDB collection '{}' ready. Documents: {}", COLLECTION_NAME, self.collection.count())

        # BM25 index (populated after documents are loaded)
        self.bm25_index: Optional[BM25Okapi] = None
        self.bm25_docs: list[str] = []
        self.bm25_ids: list[str] = []

        # Build BM25 if collection is non-empty
        if self.collection.count() > 0:
            self._build_bm25_index()

    # ─────────────────────────────────────────────────────────────
    # Document Ingestion
    # ─────────────────────────────────────────────────────────────

    def ingest_from_knowledge_base(self, knowledge_base: list[dict]) -> int:
        """
        Ingest structured knowledge base entries into ChromaDB.
        Skips documents that already exist (idempotent).
        Returns number of new documents added.
        """
        if not knowledge_base:
            logger.warning("Empty knowledge base provided.")
            return 0

        # Check existing IDs to avoid duplicates
        existing_ids = set()
        if self.collection.count() > 0:
            existing = self.collection.get(include=[])
            existing_ids = set(existing.get("ids", []))

        new_docs   = []
        new_embeds = []
        new_metas  = []
        new_ids    = []

        for i, entry in enumerate(knowledge_base):
            doc_id = f"cyberlaw_{entry['source'].replace(' ', '_')}_{entry['section'].replace(' ', '_')}_{i}"

            if doc_id in existing_ids:
                continue

            text = entry["text"]
            metadata = {k: v for k, v in entry.items() if k != "text"}

            embedding = self.embedding_model.encode(
                text,
                normalize_embeddings=True
            ).tolist()

            new_docs.append(text)
            new_embeds.append(embedding)
            new_metas.append(metadata)
            new_ids.append(doc_id)

        if new_docs:
            # Add in batches to avoid memory issues
            batch_size = 50
            for i in range(0, len(new_docs), batch_size):
                self.collection.add(
                    documents=new_docs[i:i+batch_size],
                    embeddings=new_embeds[i:i+batch_size],
                    metadatas=new_metas[i:i+batch_size],
                    ids=new_ids[i:i+batch_size]
                )
            logger.success("Added {} new documents to vector store.", len(new_docs))
            self._build_bm25_index()
        else:
            logger.info("No new documents to add (all already exist).")

        return len(new_docs)

    def ingest_from_pdf(self, pdf_path: str, metadata: dict = None) -> int:
        """
        Ingest a PDF document (IT Act PDF, court judgments, etc.)
        Requires: pdfplumber
        """
        try:
            import pdfplumber
        except ImportError:
            logger.error("pdfplumber not installed. Run: pip install pdfplumber")
            return 0

        logger.info("Ingesting PDF: {}", pdf_path)
        chunks = []

        with pdfplumber.open(pdf_path) as pdf:
            full_text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    full_text += page_text + "\n"

        chunks = self._chunk_text(full_text, pdf_path)
        if not chunks:
            logger.warning("No text extracted from PDF: {}", pdf_path)
            return 0

        knowledge_entries = []
        for i, chunk in enumerate(chunks):
            entry = {
                "text": chunk,
                "source": metadata.get("source", Path(pdf_path).stem) if metadata else Path(pdf_path).stem,
                "section": metadata.get("section", f"chunk_{i}") if metadata else f"chunk_{i}",
                "type": metadata.get("type", "pdf_document") if metadata else "pdf_document",
                "jurisdiction": "India",
                "category": metadata.get("category", "legal_document") if metadata else "legal_document",
                "keywords": "",
            }
            knowledge_entries.append(entry)

        return self.ingest_from_knowledge_base(knowledge_entries)

    def _chunk_text(self, text: str, source: str = "") -> list[str]:
        """Split text into overlapping chunks preserving legal structure."""
        # Legal-aware separators: prefer splitting at section boundaries
        separators = ["\nSection ", "\nArticle ", "\nClause ", "\nPart ", "\n\n", "\n", " "]

        chunks = []
        current_pos = 0
        text_len = len(text)

        while current_pos < text_len:
            end_pos = min(current_pos + CHUNK_SIZE, text_len)

            if end_pos < text_len:
                # Try to find a natural break point
                best_break = end_pos
                for sep in separators:
                    last_sep = text.rfind(sep, current_pos, end_pos)
                    if last_sep > current_pos + CHUNK_SIZE // 2:
                        best_break = last_sep
                        break
                end_pos = best_break

            chunk = text[current_pos:end_pos].strip()
            if len(chunk) > 100:  # Skip very short chunks
                chunks.append(chunk)

            # Move forward with overlap
            current_pos = end_pos - CHUNK_OVERLAP if end_pos < text_len else text_len

        logger.debug("Chunked '{}' into {} chunks", source, len(chunks))
        return chunks

    # ─────────────────────────────────────────────────────────────
    # BM25 Index
    # ─────────────────────────────────────────────────────────────

    def _build_bm25_index(self):
        """Build BM25 index from all documents in ChromaDB."""
        try:
            all_docs = self.collection.get(include=["documents"])
            self.bm25_docs = all_docs.get("documents", [])
            self.bm25_ids  = all_docs.get("ids", [])

            tokenized = [doc.lower().split() for doc in self.bm25_docs]
            self.bm25_index = BM25Okapi(tokenized)
            logger.info("BM25 index built with {} documents.", len(self.bm25_docs))
        except Exception as e:
            logger.error("Failed to build BM25 index: {}", e)
            self.bm25_index = None

    # ─────────────────────────────────────────────────────────────
    # Retrieval
    # ─────────────────────────────────────────────────────────────

    def retrieve(
        self,
        query: str,
        top_k: int = TOP_K,
        category_filter: Optional[str] = None,
        use_hybrid: bool = True,
        similarity_threshold: float = SIMILARITY_THRESHOLD
    ) -> list[dict]:
        """
        Hybrid retrieval: dense semantic search + BM25 keyword search.
        Returns list of dicts with text, metadata, and score.
        """
        if self.collection.count() == 0:
            logger.warning("Vector store is empty. Ingest documents first.")
            return []

        # ── Dense Retrieval ──────────────────────────────────────
        query_embedding = self.embedding_model.encode(
            query, normalize_embeddings=True
        ).tolist()

        where_filter = {"category": category_filter} if category_filter else None

        dense_results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k * 2, self.collection.count()),
            include=["documents", "metadatas", "distances"],
            where=where_filter
        )

        dense_docs  = dense_results["documents"][0]
        dense_metas = dense_results["metadatas"][0]
        # ChromaDB cosine distance → similarity
        dense_scores = [1 - d for d in dense_results["distances"][0]]

        # ── BM25 Retrieval ───────────────────────────────────────
        bm25_scores_map = {}
        if use_hybrid and self.bm25_index:
            tokenized_query = query.lower().split()
            raw_scores = self.bm25_index.get_scores(tokenized_query)

            # Normalize BM25 scores to [0, 1]
            max_score = max(raw_scores) if max(raw_scores) > 0 else 1
            normalized = raw_scores / max_score

            # Map doc ID → normalized BM25 score
            for doc_id, score in zip(self.bm25_ids, normalized):
                bm25_scores_map[doc_id] = float(score)

        # ── Combine Scores ───────────────────────────────────────
        candidate_ids = dense_results["ids"][0]
        scored = []

        for i, (doc, meta, dense_score, doc_id) in enumerate(
            zip(dense_docs, dense_metas, dense_scores, candidate_ids)
        ):
            bm25_score = bm25_scores_map.get(doc_id, 0.0)

            if use_hybrid and self.bm25_index:
                final_score = HYBRID_ALPHA * dense_score + (1 - HYBRID_ALPHA) * bm25_score
            else:
                final_score = dense_score

            scored.append({
                "text":     doc,
                "metadata": meta,
                "score":    final_score,
                "id":       doc_id,
                "dense_score": dense_score,
                "bm25_score":  bm25_score,
            })

        # Sort by final score, filter by threshold, and return top_k
        scored.sort(key=lambda x: x["score"], reverse=True)
        
        # Apply similarity threshold (especially for high precision legal text)
        top_results = [res for res in scored if res["score"] >= similarity_threshold][:top_k]

        logger.debug(
            "Retrieved {} docs. Top score: {:.3f}",
            len(top_results),
            top_results[0]["score"] if top_results else 0
        )
        return top_results

    def get_collection_stats(self) -> dict:
        """Return statistics about the vector store."""
        count = self.collection.count()
        stats = {"total_documents": count}

        if count > 0:
            all_meta = self.collection.get(include=["metadatas"])["metadatas"]
            categories = {}
            sources = {}
            types = {}

            for meta in all_meta:
                cat = meta.get("category", "unknown")
                src = meta.get("source", "unknown")
                typ = meta.get("type", "unknown")
                categories[cat] = categories.get(cat, 0) + 1
                sources[src]    = sources.get(src, 0) + 1
                types[typ]      = types.get(typ, 0) + 1

            stats["categories"] = categories
            stats["sources"]    = sources
            stats["types"]      = types

        return stats


# ─────────────────────────────────────────────────────────────────
# Singleton
# ─────────────────────────────────────────────────────────────────
_vector_store_instance: Optional[VectorStoreManager] = None

def get_vector_store() -> VectorStoreManager:
    global _vector_store_instance
    if _vector_store_instance is None:
        _vector_store_instance = VectorStoreManager()
    return _vector_store_instance
