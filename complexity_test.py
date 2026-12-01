"""
Big O test using big-O-calculator (the tool from the Week 5 lecture)
Install it first:   pip install big-O-calculator --no-deps

The calculator runs each function on lists of size 10, 100, 1,000,
10,000 and 100,000, times how long it takes, and reports which
Big O curve fits best.
"""

from bigO import BigO
from blocked_ip_checker import merge_sort, binary_search

lib = BigO()
lib._is_window = False   # Turn off Windows pop-up notifications

# ---------- Merge sort ----------
# Test on random, already sorted, and reversed lists.
print("MERGE SORT")
lib.test(merge_sort, "random")
lib.test(merge_sort, "sorted")
lib.test(merge_sort, "reversed")


# ---------- Binary search ----------
# The calculator expects a function that takes one list.
# This helper searches a sorted list for a value that is NOT there
# (the worst case, since binary search has to go all the way down).
# One search is too fast to time, so it repeats the search 1,000 times.
# It returns nothing, so the calculator does not try to check sorting.
def binary_search_worst_case(arr):
    for _ in range(1000):
        binary_search(arr, 10**12)       # A number bigger than anything in the list


print("\nBINARY SEARCH")
lib.test(binary_search_worst_case, "sorted")
