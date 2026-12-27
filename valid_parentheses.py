"""Valid Parentheses — stack, O(n) time, O(n) space."""


def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack


if __name__ == "__main__":
    assert is_valid("()[]{}")
    assert not is_valid("(]")
    print("ok")
