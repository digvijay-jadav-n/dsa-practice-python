class Solution:

    # Approach 1: Brute Force
    # Time Complexity: O(n^2)
    # Space Complexity: O(n^2)

    def maxProfitBruteForce(self, prices: list[int]) -> int:

        profit = []

        for i in range(len(prices)):
            for j in range(len(prices)):

                if i < j and prices[i] < prices[j]:
                    profit.append(prices[j] - prices[i])

        if profit == []:
            return 0
        else:
            return max(profit)


    # Approach 2: Optimized (Greedy)
    # Time Complexity: O(n)
    # Space Complexity: O(1)

    def maxProfit(self, prices: list[int]) -> int:

        min_price = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):

            if prices[i] < min_price:
                min_price = prices[i]

            profit = prices[i] - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit
```
