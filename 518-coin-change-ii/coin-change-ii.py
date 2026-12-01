class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [[0] * (amount + 1) for _ in range(len(coins) + 1)]

        for i in range(len(coins) - 1, -1, -1):
            for remaining in range(amount + 1):
                if remaining == 0:
                    dp[i][remaining] = 1
                    continue
                if remaining - coins[i] >= 0:
                    num_ways_take = dp[i][remaining - coins[i]]
                else:
                    num_ways_take = 0
                num_ways_skip = dp[i + 1][remaining]
                dp[i][remaining] = num_ways_take + num_ways_skip
        return dp[0][amount]