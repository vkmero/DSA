class Solution:
    def linear_search(self,nums,target):
        n = len(nums)

        for i in range(n):
            if nums[i]==target:
                return i
        return -1
nums = list(map(int,input().split()))
target = int(input())
obj = Solution()
print(obj.linear_search(nums,target))
