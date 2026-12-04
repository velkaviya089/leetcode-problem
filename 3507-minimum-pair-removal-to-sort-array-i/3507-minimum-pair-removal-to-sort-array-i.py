class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        count=0
        while nums!=sorted(nums):
            minSum=float('inf')
            index=0
            for i in range(len(nums)-1):
                total=nums[i]+nums[i+1]
                if total<minSum:
                    minSum=total
                    index=i
            nums[index]=minSum
            nums.pop(index+1)
            count+=1
        return count