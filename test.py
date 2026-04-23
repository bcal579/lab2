#!/usr/bin/env python3
from __future__ import annotations

# A file for testing your implementations.
# Change this code however you want.
#
# Pro-tip: write proper unit tests, e.g. by using the unittest library:
# https://docs.python.org/3/library/unittest.html


def test():
    ## Select which test you want to perform by (un)commenting these lines:
    test_sort()
    test_binary_search()


###############################################################################
## Test sorting.

def test_sort():
    ## Select which sorting algorithm you want to test by (un)commenting these lines:
    from sort.insertion_sort import InsertionSort as Sort
    # from sort.quicksort import Quicksort as Sort
    # from sort.multikey_quicksort import MultikeyQuicksort as Sort

    with Sort.debugging():  # use this construction for debugging
        text = "ABRACADABRA"
        sorter = Sort(text)
        sorter.build_index()
        sorter.check_index()
        sorter.print_index("ABRACADABRA")

    """
    # Some example performance tests.
    # Wait with these until you're pretty certain that your code works.
    alphabet = "ABCD"
    for k in range(1, 6):
        # Experiment with the size of the text:
        size = k * 1_000
        text = IndexSorter.random_text(size, alphabet)
        sorter = Sort(text)
        sorter.build_index()
        sorter.check_index()
        sorter.print_index(f"size: {size:,d}, alphabet: '{alphabet}'")
    """

    # What happens if you try different alphabet sizes?
    # (E.g., smaller ("AB") or larger ("ABC....XYZ")

    # What happens if you use only "A" as alphabet?
    # (Hint: try much smaller test sizes)


###############################################################################
## Test binary search.

def test_binary_search():
    from sort.builtin_sort import BuiltinSort
    from index.binary_search import binary_search_first

    # We start with a simple text:
    text = "ABRACADABRA"
    # The values to search for, please experiment with these:
    values = ["ABRA", "RAC", "RAD", "AA"]

    """
    # Next step is to search in a slightly larger text file, such as:
    with open("texts/bnc-tiny.txt") as f:
        text = f.read()
    # Try, e.g., to search for the following strings:
    values = ["and", "ands", ".\n", "zz", "zzzzz"]
    """

    # We use the BuiltIn sorter here, but can of course use any other sorter:
    sorter = BuiltinSort(text)
    sorter.build_index()
    sorter.check_index()
    sorter.print_index("Suffix array")

    for value in values:
        print(f"Searching for: {value!r}")
        i = binary_search_first(sorter.suffix_array, sorter.text, value)
        if i is None:
            print(" --> String not found")
        else:
            pos = sorter.suffix_array[i]
            print(f" --> String found at index: {i} --> text position: {pos}")


if __name__ == "__main__":
    test()

