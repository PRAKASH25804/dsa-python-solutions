"""Coin Change (LeetCode 322) - unbounded knapsack DP.

Given coin denominations and a target amount, return the fewest coins
needed to make the amount, or -1 if it is impossible. Unlimited coins
of each denomination.

Approach: dp[a] = fewest coins to make amount a. Build up from 0,
trying every coin that fits: dp[a] = 1 + min(dp[a - coin]).
Unreachable amounts stay at infinity.

Time:  O(amount * len(coins))
Space: O(amount)
"""


def coin_change(coins: list[int], amount: int) -> int:
    if amount == 0:
        return 0
    unreachable = amount + 1  # more coins than any valid answer
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # impossible
    assert coin_change([1], 0) == 0             # zero amount
    assert coin_change([1, 3, 4], 6) == 2       # 3 + 3 beats greedy 4 + 1 + 1
    assert coin_change([186, 419, 83, 408], 6249) == 20
    print("All coin_change tests passed.")
