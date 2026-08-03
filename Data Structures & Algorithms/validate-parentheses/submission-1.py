class Solution:
    def isValid(self, s: str) -> bool:
        open = {'(', '{', '['}
        groups = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        seen = []
        for i in s:
            if i in open:
                seen.append(i)
            elif not seen:
                return False
            elif seen.pop() != groups[i]:
                return False
        
        return not seen