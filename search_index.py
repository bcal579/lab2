#!/usr/bin/env python3
from __future__ import annotations

import io
import sys
from argparse import Namespace
from pathlib import Path

from index.index import Index
from utilities.command_parser import CommandParser
from utilities.stopwatch import Stopwatch


NUM_MATCHES = 10
CONTEXT = 40

parser = CommandParser(description="Search tool for text files.")
parser.add_argument("--textfile", "-f", type=Path, required=True,
                    help="text file (utf-8 encoded)")
parser.add_argument("--linear-search", "-l", action="store_true",
                    help="use linear search (much slower than binary search)")
parser.add_argument("--num-matches", "-n", type=int, default=NUM_MATCHES,
                    help=f"number of matches to show (default: {NUM_MATCHES} matches)")
parser.add_argument("--context", "-c", type=int, default=CONTEXT,
                    help=f"context to show to the left and right (default: {CONTEXT} characters)")
parser.add_argument("--trim-lines", "-t", action="store_true",
                    help="trim each search result to the matching line")
parser.add_argument("--search-string", "-s", nargs="*",
                    help="string(s) to search for")


def main():
    options = parser.parse_args()

    # Create a stopwatch to time the execution of each phase of the program.
    stopwatch = Stopwatch()

    # Read the text file into an index.
    text_path = options.textfile
    try:
        index = Index(path=text_path)
    except FileNotFoundError:
        exit(f"\nERROR: I cannot find the text file '{text_path}'.\n"
             f"Make sure you specify both the directory and the filename correctly.\n")
    stopwatch.finished(f"Reading {index.size()} chars from '{text_path}'")

    # Load the index if we're using it.
    if not options.linear_search:
        try:
            index.load()
        except FileNotFoundError:
            exit(f"\nERROR: I cannot find the index file '{index.index_path}'.\n"
                 f"Make sure you build the index before using it.\n")
        stopwatch.finished("Loading the index")

    # Set up the search loop.
    print()
    if options.search_string:
        sys.stdin = io.StringIO("\n".join(options.search_string))
        prompt = ""
    else:
        prompt = "Search key (ENTER to quit): "

    # The main REPL (read-eval-print loop).
    # Read search key from input line, exit if there is no more input.
    while True:
        try:
            value = input(prompt)
            assert value
        except (AssertionError, EOFError, KeyboardInterrupt):
            break

        # Search for the first occurrence of the search string.
        print(f"Searching for {value!r}:")
        stopwatch.reset()
        results = (
            index.linear_search(value) if options.linear_search
            else index.binary_search(value)
        )

        # Iterate through the search results.
        ctr = 0
        plus = ""
        for start in results:
            end = start + len(value)
            print_keyword_in_context(index.text, start, end, options)
            ctr += 1
            if ctr >= options.num_matches:
                plus = "+"
                break
        stopwatch.finished(f"Finding {ctr}{plus} matches")
        print()


def print_keyword_in_context(text: str, start: int, end: int, args: Namespace):
    """
    Print one match (between positions [start...end-1]),
    together with `args.context` bytes of context before and after.
    """
    context_start = max(0, start - args.context)
    context_end = min(len(text), end + args.context)

    prefix = text[context_start:start]
    found = text[start:end]
    suffix = text[end:context_end]

    if args.trim_lines:
        (_, _, prefix) = prefix.rpartition("\n")
        (suffix, _, _) = suffix.partition("\n")

    found = found.replace("\n", " ").replace("\r", "")
    prefix = prefix.replace("\n", " ").replace("\r", "")
    suffix = suffix.replace("\n", " ").replace("\r", "")

    print(f"{start:8d}:  {prefix:>{args.context}s}|{found}|{suffix:<{args.context}s}")


if __name__ == "__main__":
    main()

