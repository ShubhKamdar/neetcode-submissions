class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        #Using XOR to make sure that only unique numbers are left
        result = 0
        for num in nums:
            result = result ^ num
        return result