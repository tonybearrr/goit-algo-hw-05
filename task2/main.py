"""Binary search with upper bound for sorted float arrays"""
from typing import Tuple, Optional, List


def binary_search_with_upper_bound(arr: List[float], target: float) -> Tuple[int, Optional[float]]:
    """Binary search that returns number of iterations and upper bound"""
    if not arr:
        return 0, None

    left, right = 0, len(arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] >= target:
            upper_bound = arr[mid]
            right = mid - 1
        else:
            left = mid + 1

    return iterations, upper_bound


def main():
    """Demonstrate binary search with test cases"""
    test_cases = [
        ([1.1, 2.3, 3.5, 4.7, 5.9, 7.1, 8.3], 3.5),
        ([1.1, 2.3, 3.5, 4.7, 5.9, 7.1, 8.3], 3.6),
        ([1.1, 2.3, 3.5, 4.7, 5.9, 7.1, 8.3], 0.5),
        ([1.1, 2.3, 3.5, 4.7, 5.9, 7.1, 8.3], 10.0),
        ([1.5, 2.5, 3.5], 2.5),
        ([], 5.0),
    ]

    print("Binary Search with Upper Bound")
    print("=" * 60)

    for arr, target in test_cases:
        iterations, upper_bound = binary_search_with_upper_bound(arr, target)

        print(f"\nArray: {arr}")
        print(f"Target: {target}")
        print(f"Iterations: {iterations}")
        print(f"Upper bound: {upper_bound}")
        print("-" * 60)


if __name__ == "__main__":
    main()
