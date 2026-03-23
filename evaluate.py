"""
Evaluation Script
==================
Evaluates the RAG pipeline using RAGAS metrics:
- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

Usage:
    python evaluate.py
    python evaluate.py --questions custom_questions.json
"""

import json
from loguru import logger


# ─────────────────────────────────────────────────────────────────
# Test Dataset — Indian Cyber Law Q&A
# ─────────────────────────────────────────────────────────────────

EVAL_DATASET = [
    {
        "question": "What is the punishment for hacking under the IT Act 2000?",
        "ground_truth": "Under Section 66 of IT Act 2000, hacking is punishable with imprisonment up to 3 years or fine up to 5 lakh rupees or both.",
    },
    {
        "question": "What is Section 66C of IT Act?",
        "ground_truth": "Section 66C deals with identity theft. It punishes fraudulent use of electronic signature, password or unique identification of another person with imprisonment up to 3 years and fine up to 1 lakh rupees.",
    },
    {
        "question": "What are the rights of a data principal under DPDPA 2023?",
        "ground_truth": "Under DPDPA 2023, Data Principal has rights to: access information, correction and erasure, grievance redressal, and nominate another individual to exercise rights.",
    },
    {
        "question": "What is the Shreya Singhal case about?",
        "ground_truth": "Shreya Singhal v. Union of India (2015) is a Supreme Court case that struck down Section 66A of IT Act as unconstitutional for violating Article 19(1)(a) freedom of speech.",
    },
    {
        "question": "How to file a cybercrime complaint in India?",
        "ground_truth": "You can file cybercrime complaints via: cybercrime.gov.in portal, National Cyber Crime Helpline 1930, local cyber crime police station, or regular police station for cognizable offences.",
    },
    {
        "question": "What are the obligations of intermediaries under IT Rules 2021?",
        "ground_truth": "Under IT Rules 2021, Significant Social Media Intermediaries must appoint Chief Compliance Officer, Nodal Contact Person, Resident Grievance Officer. They must publish monthly compliance reports and resolve grievances within 15 days.",
    },
    {
        "question": "What is the punishment for cyber terrorism under IT Act?",
        "ground_truth": "Section 66F of IT Act prescribes punishment for cyber terrorism up to life imprisonment.",
    },
    {
        "question": "साइबर अपराध की शिकायत कैसे करें?",
        "ground_truth": "साइबर अपराध की शिकायत के लिए: cybercrime.gov.in पोर्टल पर जाएं, 1930 हेल्पलाइन पर कॉल करें, या नजदीकी साइबर पुलिस थाने जाएं।",
    },
    {
        "question": "What are CERT-In mandatory reporting requirements?",
        "ground_truth": "Under CERT-In Directions 2022, organizations must report cyber incidents within 6 hours of noticing them, maintain logs for 180 days, and synchronize clocks with NTP servers.",
    },
    {
        "question": "What is Section 79 safe harbour provision?",
        "ground_truth": "Section 79 provides that intermediaries are not liable for third-party content if they observe due diligence, do not initiate transmission or select content, and remove content upon actual knowledge of its unlawful nature.",
    },
]


def run_evaluation(questions: list[dict] = None, output_file: str = "eval_results.json"):
    """
    Run RAGAS evaluation on the RAG pipeline.
    Falls back to manual evaluation if RAGAS is not installed.
    """
    from utils.rag_pipeline import get_rag_pipeline

    logger.info("Initializing RAG pipeline for evaluation...")
    rag = get_rag_pipeline()

    eval_data = questions or EVAL_DATASET
    logger.info("Running evaluation on {} questions...", len(eval_data))

    results = []
    for i, item in enumerate(eval_data, 1):
        logger.info("Evaluating [{}/{}]: {}...", i, len(eval_data), item["question"][:60])

        result = rag.query(
            user_query=item["question"],
            top_k=6,
            translate_response=False,  # Evaluate in English
        )

        eval_item = {
            "question": item["question"],
            "ground_truth": item.get("ground_truth", ""),
            "answer": result["english_answer"] if "english_answer" in result else result["answer"],
            "contexts": [chunk["text"] for chunk in rag.vector_store.retrieve(item["question"], top_k=4)],
            "detected_language": result["detected_language"],
            "confidence": result["confidence"],
            "chunks_retrieved": result["chunks_retrieved"],
        }
        results.append(eval_item)

    # ── Try RAGAS Evaluation ─────────────────────────────────────
    ragas_scores = None
    try:
        from ragas import evaluate as ragas_evaluate
        from ragas.metrics import faithfulness, answer_relevancy, context_precision
        from datasets import Dataset

        dataset = Dataset.from_dict({
            "question": [r["question"] for r in results],
            "answer":   [r["answer"] for r in results],
            "contexts": [r["contexts"] for r in results],
            "ground_truth": [r["ground_truth"] for r in results],
        })

        logger.info("Running RAGAS evaluation...")
        ragas_result = ragas_evaluate(
            dataset,
            metrics=[faithfulness, answer_relevancy, context_precision],
        )
        ragas_scores = ragas_result.to_pandas().to_dict()
        logger.success("RAGAS evaluation complete!")

    except ImportError:
        logger.warning("RAGAS not installed. Install with: pip install ragas datasets")
        logger.info("Running basic evaluation instead...")

    # ── Basic Metrics ────────────────────────────────────────────
    high_conf   = sum(1 for r in results if r["confidence"] == "high")
    medium_conf = sum(1 for r in results if r["confidence"] == "medium")
    low_conf    = sum(1 for r in results if r["confidence"] == "low")
    avg_chunks  = sum(r["chunks_retrieved"] for r in results) / len(results)

    summary = {
        "total_questions": len(results),
        "confidence_distribution": {
            "high": high_conf,
            "medium": medium_conf,
            "low": low_conf,
        },
        "avg_chunks_retrieved": round(avg_chunks, 1),
        "ragas_scores": ragas_scores,
        "individual_results": results,
    }

    # Save results
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    # Print summary
    logger.info("=" * 60)
    logger.info("EVALUATION SUMMARY")
    logger.info("=" * 60)
    logger.info("Total questions: {}", len(results))
    logger.info("High confidence: {}/{}", high_conf, len(results))
    logger.info("Medium confidence: {}/{}", medium_conf, len(results))
    logger.info("Low confidence: {}/{}", low_conf, len(results))
    logger.info("Avg chunks retrieved: {:.1f}", avg_chunks)
    if ragas_scores:
        logger.info("RAGAS Faithfulness: {:.3f}", ragas_scores.get("faithfulness", {}).get(0, "N/A"))
        logger.info("RAGAS Answer Relevancy: {:.3f}", ragas_scores.get("answer_relevancy", {}).get(0, "N/A"))
    logger.info("Results saved to: {}", output_file)
    logger.info("=" * 60)

    return summary


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--questions", help="Path to custom questions JSON file")
    parser.add_argument("--output", default="eval_results.json", help="Output file")
    args = parser.parse_args()

    custom_questions = None
    if args.questions:
        with open(args.questions) as f:
            custom_questions = json.load(f)

    run_evaluation(custom_questions, args.output)
