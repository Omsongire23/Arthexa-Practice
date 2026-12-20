def withdraw(balance, entered_pin, expected_pin, amount):
    if entered_pin != expected_pin:
        raise ValueError("Invalid PIN")
    if amount <= 0 or amount % 100:
        raise ValueError("Amount must be a positive multiple of 100")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount


def second_largest(numbers):
    largest = second = None
    for number in numbers:
        if largest is None or number > largest:
            second, largest = largest, number
        elif number < largest and (second is None or number > second):
            second = number
    if second is None:
        raise ValueError("Need two distinct numbers")
    return second


if __name__ == "__main__":
    print("Remaining balance:", withdraw(5000, "1234", "1234", 2000))
    print("Second largest:", second_largest([7, 3, 9, 5]))
