def find_duplicates(numbers: list[int]) -> set[int]:
    seen = set()
    duplicates = set()

    for number in numbers:
        if number in seen:
            duplicates.add(number)
        seen.add(number)

    print(f"Seen numbers: {seen}")
    print(f"Duplicate numbers: {duplicates}")

    return duplicates


def remove_duplicates(numbers: list[int]) -> list[int]:
    """Return a new list keeping only the first occurrence of each number."""
    seen = set()
    unique_numbers = []

    for number in numbers:
        if number not in seen:
            seen.add(number)
            unique_numbers.append(number)

    return unique_numbers
