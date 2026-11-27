
import csv
import os

from app.evaluator import evaluate_answer
from app.metrics import (
    calculate_accuracy,
    calculate_error_rate,
    calculate_counts,
    calculate_model_performance
)


def main():
    results = []
    report_data = []

    dataset_path = "data/sample_dataset.csv"
    report_path = "reports/evaluation_report.csv"

    # Check dataset file
    if not os.path.exists(dataset_path):
        print("ERROR: Dataset file not found!")
        return

    # Read dataset
    with open(dataset_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = [
            "question",
            "ai_answer",
            "reference_answer",
            "model_name"
        ]

        if not reader.fieldnames:
            print("ERROR: CSV file is empty!")
            return

        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        missing_columns = [
            column for column in required_columns
            if column not in reader.fieldnames
        ]

        if missing_columns:
            print("ERROR: Missing CSV columns:", missing_columns)
            return

        for row in reader:
            question = row["question"].strip()
            ai_answer = row["ai_answer"].strip()
            reference_answer = row["reference_answer"].strip()
            model_name = row["model_name"].strip()

            result = evaluate_answer(ai_answer, reference_answer)

            results.append(result)

            report_data.append({
                "question": question,
                "model_name": model_name,
                "ai_answer": ai_answer,
                "reference_answer": reference_answer,
                "result": result
            })

            print("Question:", question)
            print("Model:", model_name)
            print("AI Answer:", ai_answer)
            print("Reference Answer:", reference_answer)
            print("Result:", result)
            print("-" * 40)

    # Overall evaluation
    total = len(results)
    correct, incorrect = calculate_counts(results)

    accuracy = calculate_accuracy(results)
    error_rate = calculate_error_rate(results)

    # Create reports folder
    os.makedirs("reports", exist_ok=True)

    # Save detailed report
    with open(report_path, "w", encoding="utf-8", newline="") as file:
        fieldnames = [
            "question",
            "model_name",
            "ai_answer",
            "reference_answer",
            "result"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(report_data)

    # Model-wise performance
    model_performance = calculate_model_performance(report_data)

    print("\nFINAL EVALUATION")
    print("=" * 40)
    print("Total Questions:", total)
    print("Correct Answers:", correct)
    print("Incorrect Answers:", incorrect)
    print("Accuracy:", round(accuracy, 2), "%")
    print("Error Rate:", round(error_rate, 2), "%")

    print("\nMODEL-WISE PERFORMANCE")
    print("=" * 40)

    for model_name, values in model_performance.items():
        print("Model:", model_name)
        print("Total:", values["total"])
        print("Correct:", values["correct"])
        print("Incorrect:", values["incorrect"])
        print("Accuracy:", round(values["accuracy"], 2), "%")
        print("Error Rate:", round(values["error_rate"], 2), "%")
        print("-" * 30)

    print("\nReport saved:", report_path)


if __name__ == "__main__":
    main()
