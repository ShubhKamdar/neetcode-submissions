class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []
        def dfs(start, total):
            if total == target:
                result.append(subset.copy())
                return
            if total > target:
                return
            for i in range(start, len(nums)):
                subset.append(nums[i])
                #Branch 1 - Basic Explore
                dfs(i, total + nums[i])
                #Bracnh 2 - Advanced explore with condiditions
                subset.pop()
        dfs(0,0)
        return result