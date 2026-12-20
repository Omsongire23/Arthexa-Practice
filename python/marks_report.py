import argparse


def grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"


def report(marks):
    for subject, score in marks.items():
        print(f"{subject}: {score} ({grade(score)})")
    print(f"Average: {sum(marks.values()) / len(marks):.2f}")
    print("Highest:", max(marks, key=marks.get))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--interactive", action="store_true")
    args = parser.parse_args()
    marks = {"Maths": 92, "Science": 78, "English": 64, "History": 45}
    report(marks)
    if args.interactive:
        try:
            subject = input("New subject: ").strip()
            score = float(input("Mark: "))
            if not subject or not 0 <= score <= 100:
                raise ValueError("Provide a subject and marks from 0 to 100")
            marks[subject] = score
            report(marks)
        except (ValueError, EOFError) as exc:
            print("Invalid input:", exc)
