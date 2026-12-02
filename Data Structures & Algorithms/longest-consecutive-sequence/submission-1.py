class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        length = 0

        for num in numSet:
            longest = 0
            if num - 1 not in numSet:
                while (num + longest) in numSet:
                    longest += 1

            length = max(longest, length)

        return length
