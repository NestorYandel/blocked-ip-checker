# Blocked IP Address Checker

COMP 3305: Analysis of Algorithms, Final Project
Nestor Rodriguez, Prairie View A&M University

A small security tool that checks whether an IP address is on a blocklist.

- **Sorting algorithm:** Merge Sort, O(n log n)
- **Searching algorithm:** Binary Search, O(log n)

## Files

| File | What it is |
|---|---|
| `blocked_ip_checker.py` | The main program |
| `blocklist.txt` | 1,000 sample blocked IP addresses (made up for testing) |
| `complexity_test.py` | Measures Big O using the big-O-calculator library |

## How to run

```
python blocked_ip_checker.py
```

Type an IP address to check it. Type `q` to quit.

To run the Big O test:

```
pip install big-O-calculator --no-deps
python complexity_test.py
```

## Example

```
Enter an IP address to check (or 'q' to quit): 45.33.32.156
  BLOCKED: 45.33.32.156 is on the blocklist (position 159).
  Binary search needed 10 checks out of 1000 IPs.
```

## Big O results

| Algorithm | Lecture analysis | big-O-calculator result |
|---|---|---|
| Merge Sort | Θ(n log n) | O(n log n) |
| Binary Search | Θ(log n) worst case | O(log n) |
