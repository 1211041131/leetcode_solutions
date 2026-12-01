class Solution(object):
    def rob(self, nums):
        n=len(nums)
        if n==1:
            return nums[0]
        prev=nums[0]
        prev2=0
        for i in range(1,n-1):
            pick=nums[i]
            if i >1:
                pick=nums[i]+prev2
            not_pick=prev
            curr=max(pick,not_pick)
            prev2=prev
            prev=curr

        p2=nums[1]
        pr3=0
        for i in range(2,n):
            pi=nums[2]
            if i >2:
                pi=nums[i]+pr3
            np=p2
            cu2=max(pi,np)
            pr3=p2
            p2=cu2
        return max(prev,p2)