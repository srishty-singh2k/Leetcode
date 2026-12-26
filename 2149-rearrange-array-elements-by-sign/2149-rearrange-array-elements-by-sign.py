class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        #TC=O(n) SC=O(n)
        # p = []
        # n = []
        # for num in nums:
        #     p.append(num) if num>0 else n.append(num)
        # res=[]
        # for i in range(len(p)):
        #     res.append(p[i])
        #     res.append(n[i])
        # return res

        #TC=O(n) SC=O(1)
        res=[0] * len(nums)
        p=0
        n=1
        for num in nums:
            if num>0:
                res[p]=num
                p+=2
            else:
                res[n]=num
                n+=2
        return res
