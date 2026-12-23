import math


def number(value, label):
    try:
        value = float(value)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError(f"{label} must be numeric") from exc
    if not math.isfinite(value):
        raise ValueError(f"{label} must be finite")
    return value


def total_with_tip(bill, tip):
    bill = number(bill, "Bill")
    tip = number(tip, "Tip")
    if bill < 0:
        raise ValueError("Bill must not be negative")
    if not 0 <= tip <= 100:
        raise ValueError("Tip must be between 0 and 100")
    total = bill * (1 + tip / 100)
    if not math.isfinite(total):
        raise ValueError("Total too large")
    return total


def share_per_person(bill, tip, people):
    if isinstance(people, bool):
        raise ValueError("People must be a whole number of at least 1")
    people = number(people, "People")
    if people < 1 or not people.is_integer():
        raise ValueError("People must be a whole number of at least 1")
    return total_with_tip(bill, tip) / people


if __name__ == "__main__":
    try:
        bill = input("Bill amount: ")
        tip = input("Tip percent: ")
        people = input("Number of people: ")
        print(f"Each person pays: {share_per_person(bill, tip, people):.2f}")
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
