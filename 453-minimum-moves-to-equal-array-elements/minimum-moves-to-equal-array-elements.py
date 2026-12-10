class Solution:
    def minMoves(self, nums: list[int]) -> int:
        m=min(nums)
        s=0
        for x in nums:
            s=s+abs(m-x)
        return s