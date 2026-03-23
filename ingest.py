"""
Ingestion Script
=================
Run this script ONCE to build the vector store from the
Indian cyber law knowledge base and any PDF documents.

Usage:
    python ingest.py
    python ingest.py --pdf /path/to/IT_Act.pdf --source "IT Act 2000" --category statute
    python ingest.py --pdf-dir /path/to/pdfs/
"""

import argparse
import sys
import os
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="Build Indian Cyber Law vector store",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ingest.py                             # Load built-in knowledge base
  python ingest.py --reset                     # Reset and reload from scratch
  python ingest.py --pdf IT_Act.pdf            # Add a specific PDF
  python ingest.py --pdf-dir ./legal_docs/     # Add all PDFs in a directory
        """
    )
    parser.add_argument("--pdf", type=str, help="Path to a PDF file to ingest")
    parser.add_argument("--pdf-dir", type=str, help="Directory of PDFs to ingest")
    parser.add_argument("--source", type=str, default="Custom Document", help="Source name for PDF")
    parser.add_argument("--category", type=str, default="legal_document", help="Document category")
    parser.add_argument("--reset", action="store_true", help="Reset vector store before ingesting")
    args = parser.parse_args()

    logger.info("=" * 60)
    logger.info("Indian Cyber Law RAG — Ingestion Script")
    logger.info("=" * 60)

    # Initialize vector store
    from utils.vector_store import VectorStoreManager
    vs = VectorStoreManager()

    # Optionally reset
    if args.reset:
        logger.warning("Resetting vector store...")
        import chromadb
        from chromadb.config import Settings
        client = chromadb.PersistentClient(
            path=os.getenv("CHROMA_PERSIST_DIR", "./vectorstore/chroma_db"),
            settings=Settings(anonymized_telemetry=False)
        )
        try:
            client.delete_collection(os.getenv("CHROMA_COLLECTION_NAME", "indian_cyberlaw"))
            logger.success("Collection deleted.")
        except Exception:
            pass
        # Re-initialize
        vs = VectorStoreManager()

    # ── 1. Load built-in knowledge base ─────────────────────────
    logger.info("Loading built-in Indian cyber law knowledge base...")
    from data.knowledge_base import INDIAN_CYBERLAW_KNOWLEDGE
    added = vs.ingest_from_knowledge_base(INDIAN_CYBERLAW_KNOWLEDGE)
    logger.success("Knowledge base: {} new documents added.", added)

    # ── 2. Ingest specific PDF ───────────────────────────────────
    if args.pdf:
        pdf_path = args.pdf
        if not Path(pdf_path).exists():
            logger.error("PDF not found: {}", pdf_path)
            sys.exit(1)

        logger.info("Ingesting PDF: {}", pdf_path)
        added = vs.ingest_from_pdf(
            pdf_path,
            metadata={"source": args.source, "category": args.category, "jurisdiction": "India"}
        )
        logger.success("PDF: {} chunks added from '{}'", added, pdf_path)

    # ── 3. Ingest PDF directory ──────────────────────────────────
    if args.pdf_dir:
        pdf_dir = Path(args.pdf_dir)
        if not pdf_dir.is_dir():
            logger.error("Directory not found: {}", args.pdf_dir)
            sys.exit(1)

        pdf_files = list(pdf_dir.glob("*.pdf"))
        logger.info("Found {} PDF files in {}", len(pdf_files), args.pdf_dir)

        total_added = 0
        for pdf_file in pdf_files:
            logger.info("Processing: {}", pdf_file.name)
            added = vs.ingest_from_pdf(
                str(pdf_file),
                metadata={
                    "source": pdf_file.stem,
                    "category": args.category,
                    "jurisdiction": "India"
                }
            )
            total_added += added
            logger.info("  → {} chunks added", added)

        logger.success("Total: {} chunks added from {} PDFs", total_added, len(pdf_files))

    # ── Final stats ──────────────────────────────────────────────
    logger.info("=" * 60)
    stats = vs.get_collection_stats()
    logger.success("✅ Vector Store Ready!")
    logger.info("  Total documents: {}", stats["total_documents"])
    if "categories" in stats:
        logger.info("  Categories:")
        for cat, count in stats["categories"].items():
            logger.info("    {} → {} docs", cat, count)
    logger.info("=" * 60)
    logger.info("You can now run:")
    logger.info("  Streamlit UI:  streamlit run streamlit_app.py")
    logger.info("  FastAPI:       python api_server.py")


if __name__ == "__main__":
    main()
