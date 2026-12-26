class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        result = []
        current = []

        def backtrack(index):
            if index == len(nums):
                result.append(current.copy())
                return

            # Choice 1: Include the current element
            current.append(nums[index])
            backtrack(index + 1)

            # Backtrack: Remove the element
            current.pop()

            # Choice 2: Exclude the current element
            backtrack(index + 1)

        backtrack(0)
        return result