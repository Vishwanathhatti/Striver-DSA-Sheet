class Solution:
    def isSorted(self, nums):
        #your code goes here
        non_decreasing = all(nums[i] <= nums[i+1] for i in range(len(nums)-1))
        
        non_increasing = all(nums[i] >= nums[i+1] for i in range(len(nums)-1))
        
        return non_decreasing or non_increasing
    
solution = Solution()
print(solution.isSorted([5,4,3,2,1]))
print(solution.isSorted([1,2,3,4,5]))
print(solution.isSorted([1,2,3,2,1]))