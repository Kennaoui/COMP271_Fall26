"""Complete array-based MaxHeap implementation from lecture."""


def parent(i: int) -> int:
    """Return the index of the parent of the element at index i."""
    return (i - 1) // 2


def left_child(i: int) -> int:
    """Return the index of the left child of the element at index i."""
    return 2 * i + 1


def right_child(i: int) -> int:
    """Return the index of the right child of the element at index i."""
    return 2 * i + 2


class MaxHeap:
    """An array-based max-heap."""

    def __init__(self):
        """Create an empty max-heap."""
        self.underlying = []

    def __len__(self) -> int:
        """Return the number of elements in the heap."""
        return len(self.underlying)

    def find(self):
        """Return the maximum element, or None if the heap is empty."""
        if not self.underlying:
            return None

        return self.underlying[0]

    def add(self, value) -> None:
        """Add value to the max-heap."""
        self.underlying.append(value)
        i = len(self.underlying) - 1

        # Sift up: swap with the parent while larger than the parent.
        while i > 0 and self.underlying[i] > self.underlying[parent(i)]:
            p = parent(i)
            self.underlying[i], self.underlying[p] = (
                self.underlying[p],
                self.underlying[i],
            )
            i = p

    def remove(self):
        """Remove and return the maximum, or None if the heap is empty."""
        if not self.underlying:
            return None

        top = self.underlying[0]
        last = self.underlying.pop()

        if self.underlying:
            self.underlying[0] = last
            self.restore(0)

        return top

    def restore(self, parent_index: int) -> None:
        """Restore the heap property starting at parent_index."""
        n = len(self.underlying)

        while left_child(parent_index) < n:
            largest = left_child(parent_index)
            right = right_child(parent_index)

            if right < n and self.underlying[right] > self.underlying[largest]:
                largest = right

            if self.underlying[parent_index] >= self.underlying[largest]:
                break

            self.underlying[parent_index], self.underlying[largest] = (
                self.underlying[largest],
                self.underlying[parent_index],
            )
            parent_index = largest


if __name__ == "__main__":
    heap = MaxHeap()
    values = [3, 1, 7, 5, 9, -2]

    for value in values:
        heap.add(value)

    removed = []
    while len(heap) > 0:
        removed.append(heap.remove())

    assert removed == [9, 7, 5, 3, 1, -2]
