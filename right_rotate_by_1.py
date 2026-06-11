from typing import List
class Solution:
    def left_rotate(self, nums,k):
        if k == 0:
            return nums
        temp =nums[0]
        for i in range(1,len(nums)):
            nums[i-1]=nums[i]
        nums[-1]=temp
        return self.left_rotate(nums,k-1)
nums = list(map(int,input().split()))
k = int(input())
obj = Solution()
print(obj.left_rotate(nums,k))