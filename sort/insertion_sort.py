from __future__ import annotations
from .index_sorter import IndexSorter
from utilities.progress_bar import ProgressBar


class InsertionSort(IndexSorter):
    def sort_index(self):
        # These may prove useful.
        suffix_array = self.suffix_array
        compare_suffixes = self.compare_suffixes
        swap = self.swap

        for i in ProgressBar(range(len(suffix_array)), description="Insertion sorting"):
            #---------- TASK 3: Insertion sort ------------------------------#
            j = i
            while j > 0 and compare_suffixes(suffix_array[j - 1], suffix_array[j]) > 0:
                swap(j - 1, j)
                j -= 1
            #---------- END TASK 3 ------------------------------------------#

            # When debugging, print an excerpt of the suffix array.
            if self._debug:
                self.print_index(f"i = {i}", [0, i + 1], " * ")


