
import csv
import json
import time
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent
DATASET = BASE_DIR / "datasets" / "golden_questions.json"
RESULTS_DIR = BASE_DIR / "results"
RESULTS_FILE = RESULTS_DIR / "rag_evaluation.csv"

API_URL = "http://localhost:8020/ask"


def normalize(text):
    return " ".join(
        str(text).lower().replace(".", "").replace(",", "").split()
    )


def evaluate_answer(expected, actual, expected_source):
    expected = normalize(expected)
    actual = normalize(actual)

    # Unsupported questions must receive a refusal.
    if not expected_source:
        refusal_phrases = [
            "i don't know",
            "i do not know",
            "cannot find this information",
            "not available in the available client documents",
        ]
        return any(phrase in actual for phrase in refusal_phrases)

    # Accept equivalent wording about escalation.
    if "escalat" in expected:
        return "escalat" in actual

    # General keyword matching.
    keywords = [
        word for word in expected.split()
        if len(word) > 2
    ]

    if not keywords:
        return False

    matches = sum(
        1 for word in keywords if word in actual
    )

    return matches / len(keywords) >= 0.5


def evaluate():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    questions = json.loads(
        DATASET.read_text(encoding="utf-8")
    )

    results = []

    for item in questions:
        question = item["question"]
        expected_source = item["expected_source"]

        print(f"\nQuestion {item['id']}: {question}")

        start = time.perf_counter()

        try:
            response = requests.post(
                API_URL,
                json={"question": question},
                timeout=120
            )
            response.raise_for_status()
            data = response.json()

            latency = round(
                (time.perf_counter() - start) * 1000, 2
            )

            actual_answer = data.get("answer", "")
            sources = data.get("sources", [])

            answer_pass = evaluate_answer(
                item["expected_answer"],
                actual_answer,
                expected_source
            )

            # Check expected source for answerable questions.
            # For unsupported questions, a correct refusal passes.
            if expected_source:
                source_pass = expected_source in sources
            else:
                source_pass = answer_pass

            result = {
                "id": item["id"],
                "question": question,
                "expected_answer": item["expected_answer"],
                "actual_answer": actual_answer,
                "expected_source": expected_source,
                "actual_sources": ";".join(sources),
                "answer_pass": answer_pass,
                "source_pass": source_pass,
                "latency_ms": latency,
                "status": (
                    "PASS" if answer_pass and source_pass else "FAIL"
                )
            }

        except Exception as error:
            result = {
                "id": item["id"],
                "question": question,
                "expected_answer": item["expected_answer"],
                "actual_answer": str(error),
                "expected_source": expected_source,
                "actual_sources": "",
                "answer_pass": False,
                "source_pass": False,
                "latency_ms": "",
                "status": "ERROR"
            }

        results.append(result)

        print("Status:", result["status"])
        print("Latency:", result["latency_ms"], "ms")

    with open(
        RESULTS_FILE, "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    total = len(results)
    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)

    answer_accuracy = (
        sum(r["answer_pass"] for r in results) / total * 100
    )

    source_accuracy = (
        sum(r["source_pass"] for r in results) / total * 100
    )

    latencies = [
        r["latency_ms"] for r in results
        if isinstance(r["latency_ms"], (int, float))
    ]

    print("\n===== RAG EVALUATION SUMMARY =====")
    print(f"Total questions: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Answer accuracy: {answer_accuracy:.2f}%")
    print(f"Source accuracy: {source_accuracy:.2f}%")

    if latencies:
        print(
            f"Average latency: "
            f"{sum(latencies) / len(latencies):.2f} ms"
        )

    print("Results saved:", RESULTS_FILE)


if __name__ == "__main__":
    evaluate()
