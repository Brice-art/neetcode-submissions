class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            
            if left == right:
                return nums[left]

            elif nums[left] <= nums[mid] and nums[mid] <= nums[right]:
                return nums[left]
            elif nums[left] <= nums[mid] and nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
            