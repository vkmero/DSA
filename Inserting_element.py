class Solution:
    def inserting(self,nums,target):
        nums.sort()
        def index_return(nums,target):
            for i in range(len(nums)):
                if nums[i]> target:
                    return i
            return len(nums)
        ind= index_return(nums,target)
        nums.append(0)
        for i in range(len(nums)-1,ind,-1):
            nums[i]=nums[i-1]
        nums[ind]=target
        return nums
nums = list(map(int,input().split()))
target = int(input())
obj = Solution()
print(obj.inserting(nums,target))


