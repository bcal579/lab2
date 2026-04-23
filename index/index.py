from __future__ import annotations
import pickle
import gzip
from pathlib import Path
from collections.abc import Iterable

from .binary_search import binary_search_first
from sort.index_sorter import IndexSorter
from sort.builtin_sort import BuiltinSort
from sort.insertion_sort import InsertionSort
from sort.quicksort import Quicksort
from sort.multikey_quicksort import MultikeyQuicksort


class Index:
    # Internal constant, the file suffix for a compiled index.
    INDEX_SUFFIX = ".pix"

    text: str
    suffix_array: list[int]
    text_path: Path | None
    index_path: Path | None

    def __init__(self, text: str|None = None, path: Path|None = None):
        if text is None:
            assert path, "Either 'text' or 'path' must be given"
            text = self.read_possibly_compressed(path)
        self.text = text
        self.text_path = path
        self.index_path = Path(str(path) + self.INDEX_SUFFIX) if path else None


    def build(self, sorter: str, pivot_selector: str = ""):
        """Builds the search index by calling a given sorting algorithm."""
        suffix_sorter: IndexSorter
        if sorter == "builtin":
            suffix_sorter = BuiltinSort(self.text)
        elif sorter == "insertion":
            suffix_sorter = InsertionSort(self.text)
        elif sorter == "quicksort":
            suffix_sorter = Quicksort(self.text, pivot_selector)
        elif sorter == "multikey":
            suffix_sorter = MultikeyQuicksort(self.text, pivot_selector)
        else:
            raise ValueError(f"Unknown sorting algorithm: {sorter}")
        suffix_sorter.build_index()
        self.suffix_array = suffix_sorter.suffix_array

    def size(self):
        """Returns the size of the text."""
        return len(self.text)

    def linear_search(self, value: str) -> Iterable[int]:
        """
        Generate all positions in the text file matching the given value.
        This is done by naive linear search through the text.
        """
        for start in range(self.size() - len(value)):
            end = start + len(value)
            if value == self.text[start:end]:
                yield start
        """
        # The following is too fast because str.find is implemented in C using a very good algorithm.
        # So if we use this one, it will be unfair to the rest of our code, which is implemented in Python.
        pos = -1
        while True:
            pos = self.text.find(value, pos + 1)
            if pos == -1:
                break
            yield pos
        """

    def binary_search(self, value: str) -> Iterable[int]:
        """
        Generate all positions in the text file matching the given value.
        This is done by binary search in the suffix array index.
        """
        if not self.suffix_array:
            raise ValueError("Index is not initialised")
        first = binary_search_first(self.suffix_array, self.text, value)
        if first is None:
            return

        for i in range(first, self.size()):
            start = self.suffix_array[i]
            end = start + len(value)
            if value == self.text[start:end]:
                yield start
            else:
                break

    def load(self):
        """Loads the index from a file."""
        if not self.index_path:
            raise ValueError("Unknown index file path")
        with open(self.index_path, "rb") as file:
            self.suffix_array = pickle.load(file)

    def save(self):
        """Save the index to a file."""
        if not self.index_path:
            raise ValueError("Unknown index file path")
        with open(self.index_path, "wb") as file:
            pickle.dump(self.suffix_array, file)

    def read_possibly_compressed(self, path: Path) -> str:
        """Read a text file, GZip-compressed or uncompressed."""
        if path.suffix == ".gz":
            with gzip.open(path, "rt", encoding="utf8") as file:
                return file.read()
        else:
            with open(path, "rt", encoding="utf8") as file:
                return file.read()

    def check(self):
        """Check correctness of the index."""
        sorter = BuiltinSort(self.text)
        sorter.suffix_array = self.suffix_array
        sorter.check_index()

