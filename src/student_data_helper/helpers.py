def remove_duplicates(items: list) -> list:
    """
    Remove duplicate elements from a list
    while preserving the original order.
    """
    return list(dict.fromkeys(items))


def calculate_average(numbers: list[float]) -> float:
    """
    Calculate the average of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("List cannot be empty")

    return sum(numbers) / len(numbers)


def clean_names(names: list[str]) -> list[str]:
    """
    Remove extra spaces from student names.
    """
    return [name.strip() for name in names]


def filter_passed_students(
    students: dict[str, int],
    passing_marks: int = 40
) -> dict[str, int]:
    """
    Return students who scored at least passing marks.
    """
    return {
        name: marks
        for name, marks in students.items()
        if marks >= passing_marks
    }