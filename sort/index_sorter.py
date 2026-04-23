from __future__ import annotations
from abc import abstractmethod
import contextlib
import random

from utilities.progress_bar import ProgressBar


class IndexSorter:
    """Abstract class for suffix sorting algorithms."""
    text: str
    suffix_array: list[int]

    def __init__(self, text: str):
        self.text = text

    def build_index(self):
        """Build the suffix array."""
        self.init_index()
        self.sort_index()

    def init_index(self):
        """Initialise the suffix array."""
        self.suffix_array = list(range(len(self.text)))

    @abstractmethod
    def sort_index(self):
        """Sort the initialised suffix array."""

    def swap(self, i: int, j: int):
        """Swap two indices in the suffix array."""
        sa = self.suffix_array
        (sa[i], sa[j]) = (sa[j], sa[i])

    def get_char(self, position: int) -> str:
        """
        Return the character at a given position.
        If the position points after the text, it returns the empty string ""
        """
        assert position >= 0, "Character position must be >= 0"
        try:
            return self.text[position]
        except IndexError:
            return ""

    def compare_suffixes(self, i: int, j: int) -> int:
        """
        Compare two suffixes in the text.
        The arguments point to text positions, and it
        returns -1, 0 or 1 depending on how the suffixes compare.
        """
        if i == j:
            return 0
        text = self.text
        end = len(text)
        while i < end and j < end:
            char1 = text[i]
            char2 = text[j]
            if char1 != char2:
                return -1 if char1 < char2 else 1
            i += 1
            j += 1
        return -1 if i > j else 1

    ###########################################################################
    ## The below methods are only used for debugging.
    ## You can safely ignore them.

    @staticmethod
    def random_text(size: int, alphabet: str) -> str:
        chars = random.choices(alphabet, k=size)
        return "".join(chars)

    _debug: bool = False

    @staticmethod
    @contextlib.contextmanager
    def debugging():
        """A context manager for debugging suffix sorters."""
        IndexSorter._debug = True
        tmp = ProgressBar.visible
        ProgressBar.visible = False
        try:
            yield
        finally:
            IndexSorter._debug = False
            ProgressBar.visible = tmp

    def print_index(
        self, header: str, breakpoints: list[int] = [],
        indicators: str = "  ", context: int = 3, max_suffix: int = 40,
    ):
        """Print the suffix array."""
        size = len(self.text)
        if not breakpoints:
            breakpoints = [0, size]
        digits = max(3, len(str(size)))

        print(f"--- {header}", "-" * (75-len(header)))
        print(f"{'index':>{digits+3}s}{'textpos':>{digits+6}s}      suffix")
        dotdotdot = f"{'...':>{digits+2}s}{'...':>{digits+6}s}"

        end_range = 0
        for k in breakpoints:
            start_range = k - context
            if end_range < start_range - 1:
                print(dotdotdot)
            else:
                start_range = end_range
            end_range = k + context
            for i in range(start_range, end_range):
                if 0 <= i < size:
                    ind = indicators[0]
                    for bp in range(len(breakpoints)):
                        if i >= breakpoints[bp]:
                            ind = indicators[bp+1]
                    suffix_pos = self.suffix_array[i]
                    suffix_string = (
                        self.text[suffix_pos : suffix_pos + max_suffix] + "..."
                        if suffix_pos + max_suffix <= size else
                        self.text[suffix_pos :]
                    )
                    print(f"{ind} {i:{digits}d}  --> {suffix_pos:{digits}d}  -->  {suffix_string}")
        if end_range < size:
            print(dotdotdot)
        print("-" * 80)
        print()

    def check_index(self):
        """Check correctness of the suffix array."""
        assert self.suffix_array is not None, "Index has not been built."
        assert len(self.suffix_array) == len(self.text), "Index has incorrect size."

        # Check that the suffix array contains each position exactly once.
        included = [False for _ in self.suffix_array]
        for position in self.suffix_array:
            assert not included[position], f"Index contains position {position} multiple times."
            included[position] = True
        for i, x in enumerate(included):
            assert x, f"Index does not contain position {i}."

        left = self.suffix_array[0]
        for i in ProgressBar(range(1, len(self.suffix_array)), description="Checking index"):
            right = self.suffix_array[i]
            assert self.compare_suffixes(left, right) < 0, (
                f'Ordering error in position {i}:'
                f' {left}"{self.text[left : left+10]}..."'
                f' > {right}"{self.text[right : right+10]}..."'
            )
            left = right


