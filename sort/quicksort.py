from typing import Any
from collections.abc import Callable

import random

from .index_sorter import IndexSorter
from utilities.progress_bar import ProgressBar


class Quicksort(IndexSorter):
    pivot_selector: Callable[[int, int], int]
    progress_bar: ProgressBar[Any]
    progress_bar_span_size: int

    def __init__(self, text: str, pivot_selector: str = "middle"):
        super().__init__(text)
        match pivot_selector:
            case "first":    self.pivot_selector = self.take_first
            case "middle":   self.pivot_selector = self.take_middle
            case "random":   self.pivot_selector = self.take_random
            case "median":   self.pivot_selector = self.take_median3
            case "adaptive": self.pivot_selector = self.take_adaptive
            case _:          raise ValueError(f"Unknown pivot selector: {pivot_selector}")

    def sort_index(self):
        size = len(self.suffix_array)
        with ProgressBar(total=size, description="Quicksorting") as self.progress_bar:
            self.progress_bar_span_size = size // 10_000
            self.quicksort(0, size)
            self.progress_bar.set_value(size)

    def quicksort(self, start: int, end: int):
        """
        Sort the range of `self.index.suffix_array` from `start` to `end`.
        Note that `end` points to *after* the  last element in the range.
        """
        size = end - start

        # Don't update the progress bar unnecessarily often.
        if size >= self.progress_bar_span_size:
            self.progress_bar.set_value(start)

        #---------- TASK 4: Quicksort ---------------------------------------#
        # TODO: Replace these lines with your solution!
        # Hints:
        # * Make use of the method `partition` below.
        # * Don't forget about the base case!
        raise NotImplementedError("Not yet implemented")
        #---------- END TASK 4 ----------------------------------------------#

    def partition(self, start: int, end: int) -> int:
        """
        Partition the range of `self.index.suffix_array` from `start` to `end`.
        Returns the final position of the pivot element.

        Note that `end` points to *after* the last element in the range.

        Precondition: all suffixes in the range start with the same prefix of length `offset`.
        """
        # The following may prove convenient:
        suffix_array = self.suffix_array
        compare_suffixes = self.compare_suffixes
        swap = self.swap

        # Select the pivot, and find the pivot suffix.
        pivot_index = self.pivot_selector(start, end)
        pivot_suffix = suffix_array[pivot_index]

        # Swap the pivot so that it is the first element.
        swap(start, pivot_index)
        pivot_index = start

        # Hoare partition scheme - the pointers move in opposite direction.
        lo = start + 1
        hi = end - 1

        # This is the value that will be returned in the end - the final position of the pivot.
        new_pivot_index: int

        #---------- TASK 4: Quicksort ----------------------------------------#
        # TODO: Replace these lines with your solution!
        raise NotImplementedError("Not yet implemented")
        #---------- END TASK 4 -----------------------------------------------#

        # When debugging, print an excerpt of the suffix array.
        if self._debug:
            pivot_value = (
                self.text[pivot_suffix:(pivot_suffix + 20)] + "..."
                if pivot_suffix + 20 <= len(self.text) else
                self.text[pivot_suffix:]
            )
            header = f"start: {start}, end: {end}, pivot: {pivot_value}"
            self.print_index(header, [start, new_pivot_index, new_pivot_index + 1, end], " <=> ")

        return new_pivot_index


    # We provide several different pivot selection strategies:
    #  - take_first
    #  - take_middle
    #  - take_random
    #  - take_median3
    #  - take_adaptive

    def take_first(self, start: int, end: int) -> int:
        return start

    def take_middle(self, start: int, end: int) -> int:
        return (start + end) // 2

    def take_random(self, start: int, end: int) -> int:
        return random.randrange(start, end)

    def take_median3(self, start: int, end: int) -> int:
        mid = (start + end - 1) // 2
        return self.median_of_three_index(start, mid, end - 1)

    def take_adaptive(self, start: int, end: int) -> int:
        size = end - start

        # For small arrays, just pick the first element.
        if size < 10:
            return self.take_first(start, end)

        # For medium arrays, pick median-of-three.
        if size < 100:
            return self.take_median3(start, end)

        # For large arrays, pick median-of-three of median-of-three.
        lo = start
        hi = end - 1
        mid = (lo + hi) // 2

        d = size // 8
        i = self.median_of_three_index(lo, lo + d, lo + 2 * d)
        j = self.median_of_three_index(hi, hi - d, hi - 2 * d)
        k = self.median_of_three_index(mid - d, mid, mid + d)
        return self.median_of_three_index(i, j, k)

    def median_of_three_index(self, i: int, j: int, k: int) -> int:
        pos_i = self.suffix_array[i]
        pos_j = self.suffix_array[j]
        pos_k = self.suffix_array[k]

        # Out of the below three bools, two must be equal. (Why?)
        less_or_equal_ij = self.compare_suffixes(pos_i, pos_j) <= 0
        less_or_equal_jk = self.compare_suffixes(pos_j, pos_k) <= 0
        less_or_equal_ki = self.compare_suffixes(pos_k, pos_i) <= 0

        if less_or_equal_ij == less_or_equal_jk:
            # The sequence [i], [j], [k] is ascending or descending.
            return j
        elif less_or_equal_jk == less_or_equal_ki:
            # The sequence [j], [k], [i] is ascending or descending.
            return k
        else:  # less_or_equal_ki == less_or_equal_ij
            # The sequence [k], [i], [j] is ascending or descending.
            return i


