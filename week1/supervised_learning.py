training_data = [
    (35, "Fail"),
    (40, "Fail"),
    (45, "Fail"),
    (70, "Pass"),
    (80, "Pass"),
    (90, "Pass")
]

def predict(score):
    fail_scores = []
    pass_scores = []

    for student_score, label in training_data:
        if label == "Fail":
            fail_scores.append(student_score)
        else:
            pass_scores.append(student_score)

    fail_center = sum(fail_scores) / len(fail_scores)
    pass_center = sum(pass_scores) / len(pass_scores)

    if abs(score - fail_center) < abs(score - pass_center):
        return "Fail"
    else:
        return "Pass"

print(predict(60))
