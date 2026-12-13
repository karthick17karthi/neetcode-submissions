class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        ans=0
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for k,v in d.items():
            if(v>(n//2)):
                ans=k

        return ans

            

    