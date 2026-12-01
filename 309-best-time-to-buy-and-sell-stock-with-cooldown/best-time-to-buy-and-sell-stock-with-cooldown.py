# brute force:
# at each index, dfs two decisions:
# skip or take (take means buy if can buy, or sell if can sell)


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        BUYING, HOLDING, COOLDOWN = 0, 1, 2
        dp = [[0] * 3 for _ in range(len(prices) + 1)]

        for i in range(len(prices) - 1, -1, -1):
            for state in range(2, -1, -1):
                
                # if cooldown, we can only wait
                if state == COOLDOWN:
                    dp[i][state] = dp[i + 1][BUYING]
                    continue

                # consider: skip, or take?
                skip_value = dp[i + 1][state]

                # sell
                if state == HOLDING:
                    take_value = prices[i] + dp[i + 1][COOLDOWN]
                # buy
                elif state == BUYING:
                    take_value = -prices[i] + dp[i + 1][HOLDING]

                # what made more: skipping or taking?
                dp[i][state] = max(skip_value, take_value)
        return dp[0][0]
