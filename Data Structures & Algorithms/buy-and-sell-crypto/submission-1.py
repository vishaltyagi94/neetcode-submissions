class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_diff = 0
        for i, buy in enumerate(prices):
            for j in range(i+1, len(prices)):
                
                # print("max ", max_diff)
                curr_diff = prices[j] - buy
                # print("curr ", curr_diff)
                if curr_diff > max_diff:
                    # print("change - ", max_diff)
                    max_diff = curr_diff

        return max_diff