class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # mprofit =0
        # buyy=prices[0]

        # for i in range(len(prices)):
        #     if prices[i] > buyy:
        #         mprofit = max(mprofit,prices[i]-buyy)
        #     buyy = min(buyy,prices[i])


        # return mprofit

        n= len(prices)
        min_p= float('inf')
        max_p=0

        for i in range(n):
            if min_p<prices[i]:
                p=prices[i]-min_p
                max_p=max(max_p,p)

            else:
                min_p=prices[i]

        return max_p









        