# from traitlets import List
# class Solution:
#     def MoveZeros(self, nums:List[int])-> List[int]:
#         j =0
#         for i in range(len(nums)):
#             if nums[i]!=0:
#                 nums[j],nums[i]=nums[i],nums[j]
#                 j+=1
#         return nums
# nums = list(map(int,input('Enter the numbers: ').split()))
# obj = Solution()
# print(obj.MoveZeros(nums))
#
from typing import List
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        result = []
        n = len(nums)
        for num in nums:
            if num !=0:
                result.append(num)
        for _ in range(len(result)- len(nums)):
            result.append(0)
        return result
nums = list(map(int,input('Enter the numbers: ').split()))
obj = Solution()
print(obj.moveZeroes(nums))
