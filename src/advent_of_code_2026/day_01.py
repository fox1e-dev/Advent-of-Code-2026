"""Day 1: Dusty Shed"""

import collections


def most_common(ids: list[int], n: int) -> set[int]:
    """Return the n most common IDs in list

    Args:
        n (int): number of most common elements to return
        ids (list[int]): list with gizmo IDs

    Returns:
        set[int]: list containing 3 most common occurrences
    """
    c = collections.Counter(ids)

    return {i[0] for i in c.most_common(n)}


def least_common(ids: list[int], n: int) -> set[int]:
    """Return the n least common IDs in list

    Args:
        n (int): number of least common elements to return
        ids (list[int]): list with gizmo IDs

    Returns:
        set[int]: list containing 3 most common occurrences
    """
    c = collections.Counter(ids)

    return {i[0] for i in c.most_common()[: -n - 1 : -1]}


def product_of_set(numbers: set[int] | list[int]) -> int:
    """Get product from multiplying all elements in sequence.

    Args:
        numbers (set[int] | list[int]): Numbers to multiply

    Returns:
        int: Product of multiplication
    """
    product = 1

    for n in numbers:
        product *= n

    return product


def main(filepath: str = "in/input_01-1.txt") -> None:
    """Run the solution"""
    with open(filepath, "r") as f:
        content = f.read().split()
        ids = [int(i) for i in content]

    print("Three most common product: " + str(product_of_set(most_common(ids, 3))))

    # Part 2
    print("Three least common product: " + str(product_of_set(least_common(ids, 3))))


if __name__ == "__main__":
    main()
