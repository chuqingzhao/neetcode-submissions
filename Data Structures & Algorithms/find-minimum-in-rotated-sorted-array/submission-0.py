class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        # while nums[left] < nums[right]:
        while left < right:
            mid = (left+right) // 2 
            if nums[mid] > nums[right]:
                left = mid + 1 
            else:
                right = mid # note here: it shouldnt exclude mid 
        return nums[right]
        
        
        