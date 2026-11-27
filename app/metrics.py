
def calculate_accuracy(results):
    """Calculate percentage of correct answers."""
    if len(results) == 0:
        return 0.0

    correct_answers = results.count("Correct")
    return (correct_answers / len(results)) * 100


def calculate_error_rate(results):
    """Calculate percentage of incorrect answers."""
    if len(results) == 0:
        return 0.0

    incorrect_answers = results.count("Incorrect")
    return (incorrect_answers / len(results)) * 100


def calculate_counts(results):
    """Count correct and incorrect answers."""
    correct = results.count("Correct")
    incorrect = results.count("Incorrect")

    return correct, incorrect


def calculate_model_performance(records):
    """
    Calculate performance separately for each AI model.
    Each record must contain model_name and result.
    """
    performance = {}

    for record in records:
        model_name = record["model_name"]
        result = record["result"]

        if model_name not in performance:
            performance[model_name] = {
                "total": 0,
                "correct": 0,
                "incorrect": 0
            }

        performance[model_name]["total"] += 1

        if result == "Correct":
            performance[model_name]["correct"] += 1
        else:
            performance[model_name]["incorrect"] += 1

    for model_name, values in performance.items():
        total = values["total"]

        values["accuracy"] = (
            values["correct"] / total
        ) * 100 if total else 0.0

        values["error_rate"] = (
            values["incorrect"] / total
        ) * 100 if total else 0.0

    return performance
