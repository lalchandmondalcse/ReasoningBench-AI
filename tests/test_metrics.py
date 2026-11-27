
import csv
import os

from app.evaluator import evaluate_answer
from app.metrics import (
    calculate_accuracy,
    calculate_error_rate,
    calculate_counts
)


def main():
    results = []
    report_data = []

    # Read the dataset
    with open(
        "data/sample_dataset.csv",
        "r",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            question = row["question"]
            ai_answer = row["ai_answer"]
            reference_answer = row["reference_answer"]

            # Evaluate the AI answer
            result = evaluate_answer(
                ai_answer,
                reference_answer
            )

            results.append(result)

            # Store result for CSV report
            report_data.append({
                "question": question,
                "ai_answer": ai_answer,
                "reference_answer": reference_answer,
                "result": result
            })

            print("Question:", question)
            print("AI Answer:", ai_answer)
            print("Reference Answer:", reference_answer)
            print("Result:", result)
            print("-" * 40)

    # Calculate evaluation metrics
    accuracy = calculate_accuracy(results)
    error_rate = calculate_error_rate(results)
    correct, incorrect = calculate_counts(results)

    # Save evaluation report
    os.makedirs("reports", exist_ok=True)

    with open(
        "reports/evaluation_report.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as report:

        fieldnames = [
            "question",
            "ai_answer",
            "reference_answer",
            "result"
        ]

        writer = csv.DictWriter(
            report,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(report_data)

    # Display final evaluation
    print("\nFINAL EVALUATION")
    print("=" * 30)
    print("Total Questions:", len(results))
    print("Correct Answers:", correct)
    print("Incorrect Answers:", incorrect)
    print("Accuracy:", round(accuracy, 2), "%")
    print("Error Rate:", round(error_rate, 2), "%")
    print("Report saved: reports/evaluation_report.csv")


if __name__ == "__main__":
    main()
