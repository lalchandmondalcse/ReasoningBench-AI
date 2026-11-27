
from app.evaluator import evaluate_answer

test_cases = [
    ("New Delhi", "New Delhi"),
    ("Mumbai", "New Delhi"),
    ("  new   delhi  ", "New Delhi"),
    ("Kolkata", "Kolkata"),
    ("Python", "Java")
]

for answer, reference in test_cases:
    result = evaluate_answer(answer, reference)

    print("AI Answer:", answer)
    print("Reference:", reference)
    print("Result:", result)
    print("-" * 30)
