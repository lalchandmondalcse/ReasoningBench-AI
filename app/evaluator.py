def evaluate_answer(answer, reference):
    """
    Compare AI answer with the reference answer.
    """

    answer = " ".join(answer.strip().lower().split())
    reference = " ".join(reference.strip().lower().split())

    if answer == reference:
        return "Correct"
    else:
        return "Incorrect"
