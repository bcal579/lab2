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
            # TODO: Replace these lines with your solution!
            raise NotImplementedError("Not yet implemented")
            #---------- END TASK 3 ------------------------------------------#

            # When debugging, print an excerpt of the suffix array.
            if self._debug:
                self.print_index(f"i = {i}", [0, i + 1], " * ")


