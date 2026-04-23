#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from index.index import Index
from utilities.command_parser import CommandParser
from utilities.stopwatch import Stopwatch


suffix_sorters = [
    "insertion",
    "quicksort",
    "multikey",
    "builtin",
]

pivot_selectors = [
    "middle",
    "first",
    "random",
    "median",
    "adaptive",
]


parser = CommandParser(description="Build an inverted search index.")
parser.add_argument("--textfile", "-f", required=True, type=Path,
                    help="text file (utf-8 encoded)")
parser.add_argument("--algorithm", "-a", required=True, choices=suffix_sorters,
                    help="sorting algorithm")
parser.add_argument("--pivot", "-p", choices=pivot_selectors, default=pivot_selectors[0],
                    help="pivot selectors (only for quicksort algorithms)")


def main():
    options = parser.parse_args()

    # Create stopwatches to time the execution of each phase of the program.
    stopwatch_total = Stopwatch()
    stopwatch = Stopwatch()

    # Read the text file into an index.
    text_path = options.textfile
    try:
        index = Index(path=text_path)
    except FileNotFoundError:
        exit(f"\nERROR: I cannot find the text file '{text_path}'.\n"
             f"Make sure you specify both the directory and the filename correctly.\n")
    stopwatch.finished(f"Reading {index.size()} chars from '{text_path}'")

    # Build the index using the selected sorting algorithm.
    index.build(options.algorithm, options.pivot)
    stopwatch.finished("Building index")

    # Check that the index is sorted.
    index.check()
    stopwatch.finished("Checking index")

    # Save it to an index file.
    index.save()
    stopwatch.finished(f"Saving index to '{index.index_path}'")

    stopwatch_total.finished("In total the program")


if __name__ == "__main__":
    main()

