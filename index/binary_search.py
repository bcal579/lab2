from __future__ import annotations

def binary_search_first(suffix_array: list[int], text: str, value: str) -> int | None:
    """
    Search for the *first* index in the suffix array that matches the given value.
    Returns the smallest index in the suffix array whose suffix starts with `value`,
    or None if no such index exists.

    Precondition: `suffix_array` is an alphabetically sorted array of positions
    representing suffixes in `text_file.text`.
    """

    #---------- TASK 5: Binary search returning the first index ----------#
    lo = 0
    hi = len(suffix_array) - 1
    best = None
    value_len = len(value)
    
    while lo <= hi:
        mid = (lo + hi) // 2
        mid_suffix_pos = suffix_array[mid]
        mid_str = text[mid_suffix_pos : mid_suffix_pos + value_len]
        
        if mid_str == value:
            best = mid
            hi = mid - 1
        elif mid_str < value:
            lo = mid + 1
        else:
            hi = mid - 1
            
    return best
    #---------- END TASK 5 -----------------------------------------------#

