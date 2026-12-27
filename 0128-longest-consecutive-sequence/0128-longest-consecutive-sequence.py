
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        hash_set = set(nums)
        longest = 0

        for num in hash_set:
            if num - 1 not in hash_set:
                x = num
                count = 1

                while x + 1 in hash_set:
                    count += 1
                    x += 1

                longest = max(longest, count)

        return longest
