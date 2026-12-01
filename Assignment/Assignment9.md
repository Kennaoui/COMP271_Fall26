# Assignment 9 – Min-Heaps and Sorting

## Specifications and Requirements

- Follow the **Programmer's Pact**.
- Do not use `list.sort()` or `sorted()`.
- Do not use Python's `heapq` module.
- Do not modify the original input list.
- You may assume that the input list does not contain duplicate values.
- Your implementation must correctly handle:
  - An empty list.
  - Negative numbers.
  - A mixture of positive and negative numbers.
- Start from the starter code provided in **Appendix A** and **Appendix B**.
- The array-based `MaxHeap` implementation seen in class is available in the [Week 15 code on GitHub](https://github.com/Kennaoui/COMP271_Fall26/tree/main/W_15). Read this implementation carefully and use it as a reference when implementing your `MinHeap`.

## Part 1 – Implement an Array-Based Min-Heap (5 points)

In class, we studied an array-based implementation of a `MaxHeap`. Your first task is to adapt that implementation to create a `MinHeap`.

The structure of a min-heap is very similar to that of a max-heap. However, the comparisons must enforce the **min-heap property**: every parent must be less than or equal to its children.

Complete the `MinHeap` class in `min_heap.py`.

Implement the following methods:

```python
def add(self, value) -> None:
    """Add value to the min-heap."""
```

```python
def remove(self):
    """Remove and return the minimum, or None if the heap is empty."""
```

```python
def restore(self, parent_index: int) -> None:
    """Restore the min-heap property beginning at parent_index."""
```

Your implementation must satisfy the following requirements:

1. `add()` must insert the new value at the end of the underlying list and move it upward until the min-heap property is restored.
2. `remove()` must remove and return the minimum value stored at the root.
3. After removing the root, `remove()` must move the last value to the root and call `restore()`.
4. `restore()` must move a value downward by comparing it with its children until the min-heap property is restored.
5. `find()` and `remove()` must return `None` when the heap is empty.
6. `_size` and `load_factor()` count only active entries, not tombstones.

Test your implementation with different insertion orders, empty heaps, negative values, and mixtures of positive and negative values.

## Part 2 – Sort a List Using the Min-Heap (3 points)

Complete the following function in `heap_sort.py`:

```python
def sort_heap(values: list[int]) -> list[int]:
    """
    Return a new list containing the values in ascending order.

    Do not modify the original list.
    """
```

The function must:

1. Create an empty `MinHeap`.
2. Insert every element of `values` into the min-heap, one at a time.
3. Create a new empty list for the sorted result.
4. Remove the minimum element from the heap, one at a time.
5. Append each removed element to the new list.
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

Your function must also correctly handle an empty list:

```python
print(sort_heap([]))
# []
```

Negative numbers do not require special treatment. They can be compared and stored in the heap normally.

```python
print(sort_heap([-3, -10, 4, 1]))
# [-10, -3, 1, 4]
```

## Part 3 – Analyze the Performance (2 points)

Complete the complexity-analysis section in `heap_sort.py`.

Answer the following questions:

1. What is the worst-case time complexity of inserting one element into the min-heap?
2. What is the total time complexity of inserting all `n` elements into the min-heap one at a time?
3. What is the worst-case time complexity of removing one element from the min-heap?
4. What is the total time complexity of removing all `n` elements from the min-heap?
5. What is the total time complexity of `sort_heap()`?
6. What is the additional space complexity of `sort_heap()`?

Briefly explain each answer. Do not provide only the final Big-O expressions.

## What to Submit

- `min_heap.py` – Your completed `MinHeap` implementation.
- `heap_sort.py` – Your completed `sort_heap()` function, tests, and complexity analysis.

---

# Appendix A – Starter Code for `min_heap.py`

```python
"""
Assignment 9 – Min-Heaps and Sorting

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

---

# Appendix B – Starter Code for `heap_sort.py`

```python
"""
Assignment 9 – Min-Heaps and Sorting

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

1. What is the worst-case time complexity of inserting one element into
the min-heap?

Explain your answer:

TODO


2. What is the total time complexity of inserting all n elements into
the min-heap one at a time?

Explain your answer:

TODO


3. What is the worst-case time complexity of removing one element from
the min-heap?

Explain your answer:

TODO


4. What is the total time complexity of removing all n elements from
the min-heap?

Explain your answer:

TODO


5. What is the total time complexity of sort_heap?

Explain your answer:

TODO


6. What is the additional space complexity of sort_heap?

Explain your answer:

TODO
"""


if __name__ == "__main__":
    # Add your tests below
    pass
```
