import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        target = len(nums) - k
        left = 0
        right = len(nums) - 1

        while left <= right:
            pivotIndex = random.randint(left, right)
            nums[pivotIndex], nums[right] = nums[right], nums[pivotIndex]

            pivot = nums[right]
            p = left

            for i in range(left, right):
                if nums[i] <= pivot:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1

            nums[p], nums[right] = nums[right], nums[p]

            if p == target:
                return nums[p]
            elif p < target:
                left = p + 1
            else:
                right = p - 1