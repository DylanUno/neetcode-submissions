class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result: list[list[int]] = []
        current: list[int] = []

        def dfs(i: int, rem: int) -> None:
            if rem == 0:
                result.append(current.copy())
                return
            
            if i == len(nums) or rem < 0:
                return
            
            if nums[i] > rem:
                return
            
            current.append(nums[i])
            dfs(i, rem - nums[i])

            current.pop()
            dfs(i + 1, rem)

        dfs(0, target)
        return result
        