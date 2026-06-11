from typing import List
class Solution:
    def left_rotate_by_1(self, nums: List[int]) -> List[int]:
        temp = nums[0]
        for i in range(1,len(nums)):
            nums[i-1]=nums[i]
        nums[-1]=temp
        return nums
nums = list(map(int,input('Enter the numbers: ').split()))
obj = Solution()
result = obj.left_rotate_by_1(nums)
print(result)