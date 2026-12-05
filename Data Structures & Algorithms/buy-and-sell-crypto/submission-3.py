class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #so we need to have a calculation each time we go along the window, 
        #if my left pointer is larger than my current new element we drop it

        greatest = 0
        max_profit = 0
        left = 0

        for i in range(len(prices)):
            while prices[i] < prices[left]:
                left += 1
            max_profit = max(max_profit, prices[i] - prices[left])

        

        return max_profit