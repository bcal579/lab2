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
        # TODO: Replace these lines with your solution!
        # Hints:
        # - Make use of the `multikey_partition` method below.
        # - Don't forget about the base case.
        raise NotImplementedError("Not yet implemented")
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
        # TODO: Replace these lines with your solution!
        raise NotImplementedError("Not yet implemented")
        #---------- END TASK 6 -----------------------------------------------#

        # When debugging, print an excerpt of the suffix array.
        if self._debug:
            pivot_value = "." * offset + pivot_char
            header = f"start: {start}, end: {end}, pivot: {pivot_value}"
            self.print_index(header, [start, middle_start, middle_end, end], " <=> ")

        # Return the new range containing all elements selected by the pivot char.
        # Note that `middle_end` must point to *after* the element in the range.
        return (middle_start, middle_end)


