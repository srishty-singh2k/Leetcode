class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #TC=O(n) SC=O(nums2 + res)
        set2 = set(nums2)
        res=set()
        for num in nums1:
            if num in set2:
                res.add(num)
        return list(res)

        #TC=O(n log n) SC=O(res) 
        #if sorted TC=O(n)
        # i=0
        # j=0
        # res=[]
        # nums1.sort()
        # nums2.sort()
        # while(i<len(nums1) and j<len(nums2)):
        #     if(nums1[i]<nums2[j]):
        #         i+=1
        #     elif(nums1[i]>nums2[j]):
        #         j+=1
        #     elif(nums1[i]==nums2[j]):
        #         if(len(res)==0 or nums1[i]!=res[-1]):
        #             res.append(nums1[i])
        #         i+=1
        #         j+=1
        # return res

