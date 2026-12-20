def average_marks(marks):
    if not marks:
        raise ValueError("Empty marks")
    total = 0
    for mark in marks:
        total += mark
    return total / len(marks)


if __name__ == "__main__":
    marks = [80, 70, 90]
    print("Average:", average_marks(marks))
    print("Highest:", max(marks))
