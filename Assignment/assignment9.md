# Assignment 9 – Sorting with a Min-Heap

## Overview

In class, we studied an array-based implementation of a `MaxHeap`. In this assignment, you will study that implementation, adapt it to create a `MinHeap`, and then use your min-heap as a priority queue to sort a list.

This assignment brings together:

- Array-based data structures
- Heaps
- Priority queues
- Sorting
- Time and space complexity analysis

## Code from Class

The array-based `MaxHeap` implementation seen in class is available in the [Week 15 code on GitHub](https://github.com/Kennaoui/COMP271_Fall26/tree/main/W_15).

Carefully read the max-heap code before beginning this assignment. Use it as a reference and modify the relevant comparisons and logic to implement a `MinHeap`. The overall array representation and structure of the two heap implementations will be very similar.

## Specifications and Requirements

- Follow the **Programmer's Pact**.
- Do not use `list.sort()` or `sorted()`.
- Do not use Python's `heapq` module.
- Do not modify the original input list.
- You may assume that the input list does not contain duplicate values.
- Your implementation must correctly handle:
  - An empty list
  - Negative numbers
  - A mixture of positive and negative numbers

## Part 1 – Implement `MinHeap` (5 points)

Complete the `MinHeap` class in `min_heap.py` using the starter code below.

Carefully study the max-heap implementation from the Week 15 GitHub code. The structure of a min-heap is very similar to that of a max-heap, but the comparisons must enforce the **min-heap property**: every parent must be less than or equal to its children.

Complete the following methods:

- `add`
- `remove`
- `restore`

The `find` method and the `remove` method should return the minimum value in the heap. If the heap is empty, they should return `None`.

## Part 2 – Implement `sort_heap` (3 points)

Complete `sort_heap` in `heap_sort.py`.

The function must:

1. Accept a list of integers.
2. Create an empty `MinHeap`.
3. Insert the elements of the input list into the min-heap **one at a time**.
4. Remove the elements from the min-heap **one at a time**.
5. Append each removed element to a new list.
6. Return the new list in ascending order.

The original input list must remain unchanged.

### Example

```python
values = [3, 1, 7, 5, 9]
result = sort_heap(values)

print(result)
# [1, 3, 5, 7, 9]

print(values)
# [3, 1, 7, 5, 9]
```

### Additional Examples

```python
sort_heap([])
# []

sort_heap([-3, -10, 4, 1])
# [-10, -3, 1, 4]
```

## Part 3 – Complexity Analysis (2 points)

Complete the designated complexity-analysis section in `heap_sort.py`.

Your analysis must address:

1. The total time required to insert all `n` elements into the min-heap.
2. The total time required to remove all `n` elements from the min-heap.
3. The total time complexity of `sort_heap`.
4. The additional space used by the algorithm.

Briefly explain each answer. Do not provide only the final Big-O expressions.

## Starter Code

Create the following two files and complete the indicated sections.

### `min_heap.py`

```python
"""
Assignment 9 – Sorting with a Min-Heap

Complete the MinHeap implementation below.
Do not use Python's heapq module.
"""


def parent(i: int) -> int:
    """Return the index of the parent of the element at index i."""
    return (i - 1) // 2


def left_child(i: int) -> int:
    """Return the index of the left child of the element at index i."""
    return 2 * i + 1


def right_child(i: int) -> int:
    """Return the index of the right child of the element at index i."""
    return 2 * i + 2


class MinHeap:
    """An array-based min-heap."""

    def __init__(self):
        """Create an empty min-heap."""
        self.underlying = []

    def __len__(self) -> int:
        """Return the number of elements in the heap."""
        return len(self.underlying)

    def find(self):
        """Return the minimum element, or None if the heap is empty."""
        if not self.underlying:
            return None

        return self.underlying[0]

    def add(self, value) -> None:
        """Add value to the min-heap."""
        # TODO: Implement this method.
        pass

    def remove(self):
        """Remove and return the minimum, or None if the heap is empty."""
        # TODO: Implement this method.
        pass

    def restore(self, parent_index: int) -> None:
        """Restore the min-heap property beginning at parent_index."""
        # TODO: Implement this method.
        pass
```

### `heap_sort.py`

```python
"""
Assignment 9 – Sorting with a Min-Heap

Use your MinHeap implementation to sort a list.
Do not use list.sort(), sorted(), or Python's heapq module.
"""

from min_heap import MinHeap


def sort_heap(values: list[int]) -> list[int]:
    """
    Return a new list containing the values in ascending order.

    Do not modify the original list.
    """
    # TODO: Implement this function.
    pass


"""
Complexity Analysis

1. What is the total time required to insert n elements into the min-heap?
Explain your answer:

TODO


2. What is the total time required to remove n elements from the min-heap?
Explain your answer:

TODO


3. What is the total time complexity of sort_heap?
Explain your answer:

TODO


4. What is the additional space complexity of sort_heap?
Explain your answer:

TODO
"""


if __name__ == "__main__":
    # Add your tests below.
    pass
```

## Submission

Submit both of the following completed files:

- `min_heap.py`
- `heap_sort.py`

## Grading

| Component | Points |
|---|---:|
| `MinHeap` implementation | 5 |
| `sort_heap` implementation | 3 |
| Complexity analysis | 2 |
| **Total** | **10** |

