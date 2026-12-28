"""Longest Substring Without Repeating Characters (LeetCode 3).

Approach: sliding window with a dict of each character's last index.
When a character repeats inside the current window, jump the left
edge just past its previous occurrence instead of shrinking one
step at a time.

Time:  O(n) - each index is visited once as the right edge.
Space: O(min(n, alphabet)) for the last-seen map.
"""


def length_of_longest_substring(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("dvdf") == 3
    assert length_of_longest_substring("abba") == 2
    print("All tests passed.")
