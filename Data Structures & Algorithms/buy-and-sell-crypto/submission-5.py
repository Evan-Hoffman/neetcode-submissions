class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curMax = 0

        L, R = 0, 0

        while R < len(prices):
            if prices[R] > prices[L]:
                curMax = max(curMax, prices[R] - prices[L])
            elif prices[R] <= prices[L]:
                L = R
            
            R += 1
        
        return curMax
            
        