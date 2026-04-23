#!utf-8 python3
from typing import Iterator


class SparseSet:
    """
    A sparse set is a data structure designed for representing a set of integers from a fixed range.
    It provides O(1) time complexity for insertion, lookup, removal, and clearing,
    and O(n) for iteration, where n is the number of elements currently in the set.

    Source: https://manenko.com/2021/05/23/sparse-sets.html
    """

    def __init__(self, cp: int, max_el :int) -> None:
        self.n = 0  # Number of items in the dense array
        self.max = max_el  # Maximum number of items allowed
        self.dense = [0] * cp  # Dense array that store the set's items
        self.sparse = [0] * max_el  # Sparse array sed to speed-optimise the set.

    def contains(self, el :int) -> bool:
        if el < 0 or el > self.max:
            return False
        # Double check to confirm membership
        return self.sparse[el] < self.n and self.dense[self.sparse[el]] == el

    def insert(self, el :int) -> None:
        assert(el >= 0)
        assert(el < self.max)
        assert(not self.contains(el))
        assert(not self.is_full())

        self.dense[self.n] = el
        self.sparse[el] = self.n
        self.n += 1

    def remove(self, el :int) -> None:
        assert (el >= 0)
        assert (el < self.max)
        assert (self.contains(el))
        assert (not self.is_empty())
        # Swap the element to be deleted with the last element in the dense array
        idx = self.sparse[el]
        last = self.dense[self.n - 1]
        self.dense[idx] = last
        self.sparse[last] = idx
        self.n -= 1 # Decrement the size to remove the element

    def clear(self) -> None:
        self.n = 0

    def is_empty(self) -> bool:
        return self.n == 0

    def is_full(self) -> bool:
        return self.n == self.max

    def size(self) -> int:
        return self.n

    def __iter__(self) -> Iterator[int]:
        for i in range(self.n):
            yield self.dense[i]

    def __len__(self) -> int:
        return self.n

    def __repr__(self) -> str:
        return f"SparseSet(n={self.n}, max={self.max}, dense={self.dense[:self.n]}, sparse={self.sparse[:self.max]})"


if __name__ == "__main__":
    ss = SparseSet(5, 5)
    print(ss)
    # Insert four elements
    ss.insert(1)
    ss.insert(2)
    ss.insert(3)
    ss.insert(4)
    print("After insertion")
    print(ss)
    # Remove "3"
    ss.remove(3)
    print("After removal")
    print(ss)
    ss.remove(4)
    print("After removal")
    print(ss)
    ss.clear()
    print("After clearing")
    print(ss)