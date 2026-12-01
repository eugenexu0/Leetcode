class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [[0] * (amount + 1) for _ in range(len(coins) + 1)]
        dp[len(coins)][0] = 1
        for i in range(len(coins) - 1, -1, -1):
            for remaining in range(amount + 1):
                dp[i][remaining] = dp[i + 1][remaining]
                if remaining - coins[i] >= 0:
                    dp[i][remaining] += dp[i][remaining - coins[i]]
        return dp[0][amount]