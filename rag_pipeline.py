"""
RAG Pipeline
=============
Core pipeline that combines retrieval, prompt building,
LLM generation, and multilingual support for the
Indian Cyber Law Legal Advisor chatbot.
"""

import os
from typing import Optional, Generator
from loguru import logger
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────────

LLM_PROVIDER   = os.getenv("LLM_PROVIDER", "openai")
LLM_MODEL      = os.getenv("LLM_MODEL", "gpt-4o")
LLM_TEMP       = float(os.getenv("LLM_TEMPERATURE", "0.1"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "2048"))
OLLAMA_URL     = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# ─────────────────────────────────────────────────────────────────
# System Prompt
# ─────────────────────────────────────────────────────────────────

from utils.prompts import get_system_prompt


def build_rag_prompt(query: str, retrieved_chunks: list[dict]) -> str:
    """Build the augmented prompt from query + retrieved legal context."""

    if not retrieved_chunks:
        context = "No specific legal provisions found in the database for this query."
    else:
        context_parts = []
        for i, chunk in enumerate(retrieved_chunks, 1):
            meta = chunk["metadata"]
            source_line = f"[{i}] Source: {meta.get('source', 'Unknown')} | Section: {meta.get('section', 'N/A')} | Type: {meta.get('type', 'N/A')} | Score: {chunk['score']:.3f}"
            context_parts.append(f"{source_line}\n{chunk['text']}")
        context = "\n\n{'─'*60}\n\n".join(context_parts)

    prompt = f"""LEGAL CONTEXT FROM INDIAN CYBER LAW DATABASE:
{'='*60}
{context}
{'='*60}

USER QUERY: {query}

Please provide a comprehensive legal answer based strictly on the above context. Structure your response as:

## Legal Position
[Clear answer to the query]

## Relevant Law / Provisions
[Cite exact sections, acts, case laws with proper references]

## Explanation
[Plain language explanation of the law and its application]

## Punishment / Penalty (if applicable)
[Exact imprisonment term and/or fine as specified in law]

## Procedure / Steps (if applicable)
[How to file complaint, seek remedy, etc.]

## ⚠️ Disclaimer
[Standard legal disclaimer in the user's language]"""

    return prompt


# ─────────────────────────────────────────────────────────────────
# LLM Providers
# ─────────────────────────────────────────────────────────────────

def _get_openai_response(prompt: str, system_prompt: str, history: list[dict] = None) -> str:
    """Get response from OpenAI API."""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        messages = [{"role": "system", "content": system_prompt}]
        if history:
            messages.extend(history[-6:])  # Keep last 3 turns for context
        messages.append({"role": "user", "content": prompt})

        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=messages,
            temperature=LLM_TEMP,
            max_tokens=LLM_MAX_TOKENS,
        )
        return response.choices[0].message.content

    except ImportError:
        raise ImportError("OpenAI library not installed. Run: pip install openai")
    except Exception as e:
        raise RuntimeError(f"OpenAI API error: {e}")


def _get_anthropic_response(prompt: str, system_prompt: str, history: list[dict] = None) -> str:
    """Get response from Anthropic Claude API."""
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

        messages = []
        if history:
            for msg in history[-6:]:
                messages.append({"role": msg["role"], "content": msg["content"]})
        messages.append({"role": "user", "content": prompt})

        response = client.messages.create(
            model=LLM_MODEL,
            system=system_prompt,
            messages=messages,
            temperature=LLM_TEMP,
            max_tokens=LLM_MAX_TOKENS,
        )
        return response.content[0].text

    except ImportError:
        raise ImportError("Anthropic library not installed. Run: pip install anthropic")
    except Exception as e:
        raise RuntimeError(f"Anthropic API error: {e}")


def _get_ollama_response(prompt: str, system_prompt: str, history: list[dict] = None) -> str:
    """Get response from local Ollama (privacy-first, no API key needed)."""
    try:
        import requests

        messages = [{"role": "system", "content": system_prompt}]
        if history:
            messages.extend(history[-6:])
        messages.append({"role": "user", "content": prompt})

        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": LLM_MODEL,
                "messages": messages,
                "options": {
                    "temperature": LLM_TEMP,
                    "num_predict": LLM_MAX_TOKENS,
                },
                "stream": False,
            },
            timeout=120
        )
        response.raise_for_status()
        return response.json()["message"]["content"]

    except Exception as e:
        raise RuntimeError(f"Ollama API error: {e}")


def get_llm_response(prompt: str, system_prompt: str, history: list[dict] = None) -> str:
    """Route to the correct LLM provider based on configuration."""
    provider = LLM_PROVIDER.lower()

    if provider == "openai":
        return _get_openai_response(prompt, system_prompt, history)
    elif provider == "anthropic":
        return _get_anthropic_response(prompt, system_prompt, history)
    elif provider == "ollama":
        return _get_ollama_response(prompt, system_prompt, history)
    else:
        raise ValueError(f"Unknown LLM provider: {provider}. Choose: openai, anthropic, ollama")


# ─────────────────────────────────────────────────────────────────
# Main RAG Pipeline
# ─────────────────────────────────────────────────────────────────

class IndianCyberLawRAG:
    """
    Main RAG pipeline for Indian Cyber Law Legal Advisor.
    Supports multilingual queries and responses.
    """

    def __init__(self):
        from utils.vector_store import get_vector_store
        from utils.multilingual import multilingual_handler

        self.vector_store       = get_vector_store()
        self.multilingual       = multilingual_handler
        self.conversation_history: list[dict] = []

        logger.info("IndianCyberLawRAG initialized. Provider: {}, Model: {}", LLM_PROVIDER, LLM_MODEL)

    def initialize_knowledge_base(self):
        """Load the built-in Indian cyber law knowledge base into vector store."""
        if self.vector_store.collection.count() == 0:
            logger.info("Vector store empty. Loading Indian cyber law knowledge base...")
            from data.knowledge_base import INDIAN_CYBERLAW_KNOWLEDGE
            added = self.vector_store.ingest_from_knowledge_base(INDIAN_CYBERLAW_KNOWLEDGE)
            logger.success("Knowledge base loaded: {} documents added.", added)
        else:
            logger.info("Vector store already populated with {} documents.", self.vector_store.collection.count())

    def query(
        self,
        user_query: str,
        top_k: int = 6,
        category_filter: Optional[str] = None,
        user_language: Optional[str] = None,
        translate_response: bool = True,
        mode: str = "general",
    ) -> dict:
        """
        Process a cyber law query and return a structured response.

        Args:
            user_query: Question in any supported language
            top_k: Number of documents to retrieve
            category_filter: Filter by category (e.g., 'criminal_offence', 'data_protection')
            user_language: Force a specific language code (auto-detected if None)
            translate_response: Whether to translate the response back to user's language
            mode: Prompt mode (e.g., general, complaint, document, article)

        Returns:
            dict with: answer, sources, detected_language, translated, confidence
        """
        logger.info("Processing query: {}...", user_query[:80])

        # ── Step 1: Language Detection ────────────────────────────
        detected_lang = user_language or self.multilingual.detect_language(user_query)
        logger.debug("Detected language: {}", detected_lang)

        # ── Step 2: Translate Query to English ────────────────────
        english_query, _ = self.multilingual.translate_to_english(user_query, detected_lang)
        logger.debug("English query: {}...", english_query[:80])

        # ── Step 3: Retrieve Relevant Legal Documents ─────────────
        retrieved_chunks = self.vector_store.retrieve(
            query=english_query,
            top_k=top_k,
            category_filter=category_filter,
        )
        logger.debug("Retrieved {} chunks. Top score: {:.3f}",
                     len(retrieved_chunks),
                     retrieved_chunks[0]["score"] if retrieved_chunks else 0)

        # ── Step 4: Confidence Check ──────────────────────────────
        confidence = "high"
        if not retrieved_chunks:
            confidence = "none"
        elif retrieved_chunks[0]["score"] < 0.3:
            confidence = "low"
        elif retrieved_chunks[0]["score"] < 0.55:
            confidence = "medium"

        # ── Step 5: Build RAG Prompt ──────────────────────────────
        augmented_prompt = build_rag_prompt(english_query, retrieved_chunks)

        # ── Step 6: Generate LLM Response ────────────────────────
        try:
            system_prompt = get_system_prompt(mode)
            english_answer = get_llm_response(augmented_prompt, system_prompt, self.conversation_history)
        except Exception as e:
            logger.error("LLM generation failed: {}", e)
            english_answer = f"I encountered an error generating the response: {str(e)}"
            confidence = "error"

        # ── Step 7: Translate Response (if needed) ────────────────
        final_answer = english_answer
        translated = False

        if translate_response and detected_lang != "en":
            try:
                final_answer = self.multilingual.translate_response(
                    english_answer,
                    target_lang=detected_lang,
                    preserve_citations=True
                )
                translated = True
                logger.debug("Response translated to: {}", detected_lang)
            except Exception as e:
                logger.warning("Response translation failed: {}. Using English.", e)
                final_answer = english_answer

        # ── Step 8: Update Conversation History ───────────────────
        self.conversation_history.append({"role": "user", "content": english_query})
        self.conversation_history.append({"role": "assistant", "content": english_answer})

        # Keep only last 10 turns (20 messages)
        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]

        # ── Step 9: Format Sources ────────────────────────────────
        sources = []
        for chunk in retrieved_chunks:
            meta = chunk["metadata"]
            sources.append({
                "source":   meta.get("source", "Unknown"),
                "section":  meta.get("section", "N/A"),
                "type":     meta.get("type", "N/A"),
                "category": meta.get("category", "N/A"),
                "score":    round(chunk["score"], 3),
                "snippet":  chunk["text"][:200] + "..." if len(chunk["text"]) > 200 else chunk["text"],
            })

        return {
            "answer":            final_answer,
            "english_answer":    english_answer,
            "sources":           sources,
            "detected_language": detected_lang,
            "translated":        translated,
            "confidence":        confidence,
            "query_english":     english_query,
            "chunks_retrieved":  len(retrieved_chunks),
        }

    def clear_history(self):
        """Clear conversation history (start a new session)."""
        self.conversation_history = []
        logger.info("Conversation history cleared.")

    def add_pdf_document(self, pdf_path: str, metadata: dict = None) -> int:
        """Add a custom PDF document (e.g., new court judgment, RBI circular)."""
        return self.vector_store.ingest_from_pdf(pdf_path, metadata)


# ─────────────────────────────────────────────────────────────────
# Singleton
# ─────────────────────────────────────────────────────────────────
_rag_instance: Optional[IndianCyberLawRAG] = None

def get_rag_pipeline() -> IndianCyberLawRAG:
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = IndianCyberLawRAG()
        _rag_instance.initialize_knowledge_base()
    return _rag_instance
