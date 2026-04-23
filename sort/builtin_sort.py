from __future__ import annotations
from functools import cmp_to_key

from .index_sorter import IndexSorter


class BuiltinSort(IndexSorter):
    def sort_index(self):
        self.suffix_array.sort(
            key=cmp_to_key(self.compare_suffixes)
        )

