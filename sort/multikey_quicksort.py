from __future__ import annotations
from .quicksort import Quicksort
from utilities.progress_bar import ProgressBar


class MultikeyQuicksort(Quicksort):

    def sort_index(self):
        size = len(self.suffix_array)
        with ProgressBar(total=size, description="Multikey quicksorting") as self.progress_bar:
            self.progress_bar_span_size = size // 10_000
            self.multikey_quicksort(0, size, 0)
            self.progress_bar.set_value(size)

    def multikey_quicksort(self, start: int, end: int, offset: int):
        """
        Sort the range of `index.suffix_array` from `start` to `end`.
        Note that `end` points to *after* the  last element in the range.

        Precondition: all suffixes in the range start with the same prefix of length `offset`.
        """
        size = end - start

        # Don't update the progress bar unnecessarily often.
        if size >= self.progress_bar_span_size:
            self.progress_bar.set_value(start)

        #---------- TASK 6 (optional): Multikey quicksort --------------------#
        if size <= 1:
            return
        
        mid_start, mid_end = self.multikey_partition(start, end, offset)
        
        self.multikey_quicksort(start, mid_start, offset)
        if self.get_char(self.suffix_array[mid_start] + offset) != "":
            self.multikey_quicksort(mid_start, mid_end, offset + 1)
        self.multikey_quicksort(mid_end, end, offset)
        #---------- END TASK 6 -----------------------------------------------#

    def multikey_partition(self, start: int, end: int, offset: int) -> tuple[int, int]:
        """
        Partition the range of `index.suffix_array` from `start` to `end` into three parts.
        - All suffixes in the middle part share the same character at position `offset`.
        - All suffixes in the left part have a smaller character at position `offset`.
        - All suffixes in the right part have a larger character at position `offset`.

        Returns the range of the middle part.

        Note that `end` points to *after* the last element in the range.

        Precondition: all suffixes in the range start with the same prefix of length `offset`.
        """
        # These may prove useful.
        suffix_array = self.suffix_array
        get_char = self.get_char
        swap = self.swap

        # Select the pivot, and find the pivot character.
        pivot_index = self.pivot_selector(start, end)
        pivot_char = get_char(suffix_array[pivot_index] + offset)

        # Swap the pivot so that it is the first element.
        swap(start, pivot_index)
        pivot_index = start

        # Initialise the middle pointers.
        middle_start = start
        middle_end = end

        #---------- TASK 6 (optional): Multikey quicksort --------------------#
        middle_start = start + 1
        curr = start + 1
        hi = end - 1
        
        while curr <= hi:
            char_curr = get_char(suffix_array[curr] + offset)
            if char_curr < pivot_char:
                swap(middle_start, curr)
                middle_start += 1
                curr += 1
            elif char_curr == pivot_char:
                curr += 1
            else:
                swap(curr, hi)
                hi -= 1
                
        middle_start -= 1
        swap(start, middle_start)
        middle_end = curr
        #---------- END TASK 6 -----------------------------------------------#

        # When debugging, print an excerpt of the suffix array.
        if self._debug:
            pivot_value = "." * offset + pivot_char
            header = f"start: {start}, end: {end}, pivot: {pivot_value}"
            self.print_index(header, [start, middle_start, middle_end, end], " <=> ")

        # Return the new range containing all elements selected by the pivot char.
        # Note that `middle_end` must point to *after* the element in the range.
        return (middle_start, middle_end)


