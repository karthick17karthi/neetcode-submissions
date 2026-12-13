class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n=len(nums)
        nn=0
        
        ans=[]
        for i in range(n):
            if(nums[i]!=val):
                ans.append(nums[i])
            else:
                continue
            nn+=1
        vip=nn
        while(nn!=n):
            ans.append(val)
            nn+=1
        for i in range(n):
            nums[i]=ans[i]
        return vip
                 