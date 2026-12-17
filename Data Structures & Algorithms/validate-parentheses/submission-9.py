class Solution:
    def isValid(self, s: str) -> bool:
        from collections import deque

        def is_opener(bracket: str) -> bool:
            if bracket in ['{', '[', '(']:
                return True
            else:
                return False

        def find_closer(bracket: str) -> bool:
            match bracket:
                case '{':
                    return '}'
                case '[':
                    return ']'
                case '(':
                    return ')'
                case _ :
                    raise ValueError(f"Bracket `{bracket}` is invalid.")

        if not s or (len(s) % 2) == 1:
            return False

        stack = deque()

        for i, bracket in enumerate(s):
            if is_opener(bracket):
                stack.append(bracket)
            else:
                if not stack:
                    return False
                element = stack.pop()
                if bracket != find_closer(element):
                    return False
    
        return True if not stack else False