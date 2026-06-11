class Solution:
    def right_rotate(self,nums,k):

        def reverse(nums,l,r):
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1
            return nums
        reverse(nums,0,len(nums)-1)
        reverse(nums,0,k-1)
        reverse(nums,k,len(nums)-1)
        return nums
nums = list(map(int,input().split()))
k = int(input())
obj = Solution()
print(obj.right_rotate(nums,k))
