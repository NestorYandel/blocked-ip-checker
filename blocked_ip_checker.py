"""
Blocked IP Address Checker
COMP 3305: Analysis of Algorithms - Final Project
Author: Nestor Rodriguez

What this program does:
  1. Reads a list of blocked (dangerous) IP addresses from blocklist.txt
  2. Sorts the list using MERGE SORT          -> O(n log n)
  3. Lets you type in an IP address and checks if it is blocked
     using BINARY SEARCH                       -> O(log n)
"""


# ---------------------------------------------------------------
# Step 1: Turn an IP address into a number
# ---------------------------------------------------------------
# Why? If we sort IPs as text, Python compares them letter by letter.
# That puts "10.0.0.10" BEFORE "10.0.0.9" (because "1" < "9"), which is wrong.
# Turning each IP into one number fixes this so sorting works correctly.
#
# An IP has 4 parts, each from 0 to 255. Example: 10.0.0.9
#   number = 10*256^3 + 0*256^2 + 0*256 + 9 = 167772169

def ip_to_number(ip):
    parts = ip.strip().split(".")

    if len(parts) != 4:
        return None                      # Not a valid IP address

    number = 0
    for part in parts:
        if not part.isdigit() or int(part) > 255:
            return None                  # Not a valid IP address
        number = number * 256 + int(part)

    return number


def number_to_ip(number):
    # Does the opposite of ip_to_number, so we can print IPs again.
    parts = []
    for _ in range(4):
        parts.append(str(number % 256))
        number = number // 256
    parts.reverse()
    return ".".join(parts)


# ---------------------------------------------------------------
# Step 2: Merge sort (same approach as the Week 9 lecture)
# ---------------------------------------------------------------
# Divide and conquer:
#   - Split the list in half again and again until each piece has 1 value
#   - Merge the pieces back together in order
# Time: O(n log n) in the best, average, and worst case.

def merge_sort(numbers):
    if len(numbers) <= 1:                # Base case: already sorted
        return numbers

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])  # Sort the left half
    right = merge_sort(numbers[middle:]) # Sort the right half
    return merge(left, right)            # Combine the two sorted halves


def merge(left, right):
    result = []
    i = 0                                # Next value in left
    j = 0                                # Next value in right

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # Take the smaller value
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])              # Copy any leftovers
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------
# Step 3: Binary search (same approach as the Week 7 lecture)
# ---------------------------------------------------------------
# Only works on a SORTED list. That is why we merge sort first.
# Each check cuts the remaining list in half.
# Time: O(log n). Best case O(1) if the middle value is the answer.
#
# Returns two things:
#   - the index where the target was found (or -1 if not found)
#   - how many checks it took (so we can show how fast it is)

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    checks = 0

    while low <= high:
        mid = (low + high) // 2
        checks += 1

        if arr[mid] == target:
            return mid, checks           # Found it
        elif target < arr[mid]:
            high = mid - 1               # Look in the left half
        else:
            low = mid + 1                # Look in the right half

    return -1, checks                    # Not in the list


# ---------------------------------------------------------------
# Step 4: Read the blocklist file
# ---------------------------------------------------------------

def load_blocklist(filename):
    numbers = []
    with open(filename) as file:
        for line in file:
            number = ip_to_number(line)
            if number is not None:       # Skip blank or broken lines
                numbers.append(number)
    return numbers


# ---------------------------------------------------------------
# Main program
# ---------------------------------------------------------------

def main():
    print("=== Blocked IP Address Checker ===\n")

    blocklist = load_blocklist("blocklist.txt")
    print("Loaded", len(blocklist), "blocked IP addresses.")
    print("First 3 BEFORE sorting:", [number_to_ip(n) for n in blocklist[:3]])

    sorted_blocklist = merge_sort(blocklist)
    print("First 3 AFTER merge sort:", [number_to_ip(n) for n in sorted_blocklist[:3]])
    print()

    while True:
        ip = input("Enter an IP address to check (or 'q' to quit): ").strip()

        if ip.lower() == "q":
            print("Goodbye!")
            break

        target = ip_to_number(ip)
        if target is None:
            print("  That is not a valid IP address. Example: 192.168.1.10\n")
            continue

        index, checks = binary_search(sorted_blocklist, target)

        if index == -1:
            print("  ALLOWED: " + ip + " is not on the blocklist.")
        else:
            print("  BLOCKED: " + ip + " is on the blocklist (position " + str(index) + ").")
        print("  Binary search needed", checks, "checks out of", len(sorted_blocklist), "IPs.\n")


if __name__ == "__main__":
    main()
