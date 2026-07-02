class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        for num in nums:
            s.add(num)
        
        res = 0
        for num in nums:
            if not num - 1 in s:
                count = 0
                i = num
                while i in s:
                    count += 1
                    i += 1
                res = max(res, count)
        
        return res
