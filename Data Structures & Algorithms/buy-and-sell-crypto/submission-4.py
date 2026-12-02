class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_diff = 0
        min_buy = prices[0]
        max_sell = 0
        for i in range(len(prices)-1):
            buy = prices[i+1]
            print("buy",buy)
            diff = buy - min_buy
            print(diff)
            if max_diff < diff:
                max_diff = diff
                print("max_df",max_diff)
                
                # min_buy = buy
                print("min_buy",min_buy)
            if buy < min_buy:
                min_buy = buy
                print(min_buy)
        return max_diff

        # for i, buy in enumerate(prices):
        #     for j in range(i+1, len(prices)):
                
        #         # print("max ", max_diff)
        #         curr_diff = prices[j] - buy
        #         # print("curr ", curr_diff)
        #         if curr_diff > max_diff:
        #             # print("change - ", max_diff)
        #             max_diff = curr_diff

        # return max_diff