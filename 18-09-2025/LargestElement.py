class Solution:
    def largestElement(self, nums):
        for i in range(len(nums)):
            nums[i] = int(''.join(sorted(str(nums[i]))))
        return max(nums)
    

solution = Solution()
print(solution.largestElement([-123, -456, -789, -239]))