class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        from collections import deque
        import operator

        operators = {
                     '+': operator.add,
                     '-': operator.sub,
                     '*': operator.mul,
                     '/': operator.truediv,
                     }

        nums = deque()

        for el in tokens:
            # Add numbers to compute next to stack
            if el not in operators:
                nums.append(int(el))
            # Perform operation on operator hit
            else:
                if nums:
                    op_1=nums.pop()
                    op_2=nums.pop()
                    result = int(operators[el](op_2, op_1))
                    nums.append(result)
                else:
                    return 0

        return nums.pop()