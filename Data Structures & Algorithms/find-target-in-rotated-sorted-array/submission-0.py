class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            else:
                if nums[left] <= nums[mid]: #that means left is sorted
                    #now lets check it target exists in left sorted part
                    if nums[left] <= target and target <= nums[mid]:
                        right = mid
                    else:
                        left = mid + 1
                elif nums[mid] <= nums[right]:
                    if nums[mid] <= target and target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid
        return -1