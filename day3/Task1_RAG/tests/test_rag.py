
import requests
import csv
from pathlib import Path

API_URL = "http://localhost:8020/ask"

questions = [
    {
        "question": "How many days do customers have to request a refund?",
        "expected": "7 days",
        "source": "refund_policy.txt"
    },
    {
        "question": "How long do approved refunds take to process?",
        "expected": "5 to 7 business days",
        "source": "refund_policy.txt"
    },
    {
        "question": "Are fully downloaded digital products eligible for refunds?",
        "expected": "not eligible",
        "source": "refund_policy.txt"
    },
    {
        "question": "What information is required for a refund request?",
        "expected": "order ID",
        "source": "refund_policy.txt"
    },
    {
        "question": "How long does standard delivery take?",
        "expected": "3 to 5 business days",
        "source": "delivery_policy.txt"
    },
    {
        "question": "How long does express delivery take?",
        "expected": "1 to 2 business days",
        "source": "delivery_policy.txt"
    },
    {
        "question": "What should customers do if an order has not arrived within 7 business days?",
        "expected": "contact support",
        "source": "delivery_policy.txt"
    },
    {
        "question": "What is the normal support response time?",
        "expected": "24 hours",
        "source": "support_policy.txt"
    },
    {
        "question": "Should customers share their passwords or OTP codes with support?",
        "expected": "never",
        "source": "support_policy.txt"
    },
    {
        "question": "What is the company CEO's name?",
        "expected": "I don't know",
        "source": "unknown"
    }
]


def run_tests():
    results = []

    for index, item in enumerate(questions, start=1):
        try:
            response = requests.post(
                API_URL,
                json={"question": item["question"]},
                timeout=150
            )

            response.raise_for_status()

            data = response.json()
            answer = data["answer"]
            sources = data["sources"]

            if item["source"] == "unknown":
                passed = "I don't know" in answer
            else:
                passed = (
                    item["expected"].lower() in answer.lower()
                    and item["source"] in sources
                )

            status = "PASS" if passed else "FAIL"

            results.append({
                "question": item["question"],
                "expected": item["expected"],
                "answer": answer,
                "sources": ", ".join(sources),
                "status": status
            })

            print(f"\nQ{index}: {item['question']}")
            print("Answer:", answer)
            print("Sources:", sources)
            print("Status:", status)

        except Exception as error:
            print(f"Q{index} ERROR:", error)

            results.append({
                "question": item["question"],
                "expected": item["expected"],
                "answer": str(error),
                "sources": "",
                "status": "ERROR"
            })

    output_file = Path(__file__).resolve().parents[1] / "data" / "test_results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "question", "expected", "answer",
                "sources", "status"
            ]
        )
        writer.writeheader()
        writer.writerows(results)

    passed = sum(r["status"] == "PASS" for r in results)

    print("\n========== RAG EVALUATION ==========")
    print("Total questions:", len(results))
    print("Passed:", passed)
    print("Failed:", len(results) - passed)
    print("Success rate:", round(passed / len(results) * 100, 2), "%")
    print("Results saved:", output_file)


if __name__ == "__main__":
    run_tests()
