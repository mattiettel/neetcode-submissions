class Solution:
    def isValid(self, s: str) -> bool:
        from collections import deque

        close_to_open = {
            '}' : '{',
            ']' : '[',
            ')' : '(',
        }

        stack = deque()

        for i, el in enumerate(s):
            if el in close_to_open:
                # Closing before an opening bracket exists
                if not stack:
                    return False
                # Closing bracket -> pop predecessor
                last_el = stack.pop()
                if last_el != close_to_open[el]:
                    return False
            # Opening bracket -> append
            else:
                stack.append(el)

        return True if not stack else False