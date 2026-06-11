from typing import List
class Solution:
    def remove_duplicates(self, nums: List[int]) -> List[int]:
        seen = set()
        result =[]

        for num in nums:
            if num not in seen:
                seen.add(num)
                result.append(num)
        return result

nums = list(map(int,input('Enter the numbers: ').split()))
obj = Solution()
print(obj.remove_duplicates(nums))