"""
Week 1 — Python for DSA + Complexity Analysis

Do these in order. Don't look anything up until you've genuinely tried —
that struggle is where the learning happens.
"""

# ---------------------------------------------------------------
# Task 1: Warm-up with core Python structures
# ---------------------------------------------------------------
# Write a function that takes a list of integers and returns a new list
# with duplicates removed, preserving the original order.
def remove_duplicates(nums):
    pass  # TODO


# ---------------------------------------------------------------
# Task 2: Dictionaries
# ---------------------------------------------------------------
# Write a function that takes a string and returns a dictionary mapping
# each character to how many times it appears.
def char_count(s):
    pass  # TODO


# ---------------------------------------------------------------
# Task 3: Complexity analysis (answer in comments, no code needed)
# ---------------------------------------------------------------
# For each snippet below, write its time complexity as a comment
# (e.g. O(n), O(n^2), O(log n)).

def snippet_a(nums):
    total = 0
    for n in nums:
        total += n
    return total
# Your answer: O(?)


def snippet_b(nums):
    total = 0
    for i in nums:
        for j in nums:
            total += i * j
    return total
# Your answer: O(?)


def snippet_c(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count
# Your answer: O(?)


# ---------------------------------------------------------------
# Task 4: First LeetCode problems (solve on leetcode.com, then paste
# your final solution back here for your records)
# ---------------------------------------------------------------
# - Two Sum
# - Contains Duplicate
# - Valid Anagram
# - Reverse String
# - Valid Palindrome


if __name__ == "__main__":
    # Quick sanity checks — run this file (▶ button in VS Code) to test yourself
    print(remove_duplicates([1, 2, 2, 3, 1]))  # expect [1, 2, 3]
    print(char_count("hello"))                 # expect {'h':1,'e':1,'l':2,'o':1}
    print(snippet_c(16))                       # expect 4
