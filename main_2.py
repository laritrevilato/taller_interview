def count_occurrences(numbers: list[int]) -> dict[int, int]:
    """Return the number of times each value appears."""
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1
    return counts


if __name__ == "__main__":
    numbers = [3, 1, 3, 2, 1]
    print("Numbers:", numbers)
    print("Counts:", count_occurrences(numbers))
