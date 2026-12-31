class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:

            if token == "+":
                right = stack.pop()
                left = stack.pop()
                opr = left + right
                stack.append(opr)

            elif token == "-":
                right = stack.pop()
                left = stack.pop()
                opr = left - right
                stack.append(opr)

            elif token == "*":
                right = stack.pop()
                left = stack.pop()
                opr = left * right
                stack.append(opr)

            elif token == "/":
                right = stack.pop()
                left = stack.pop()
                opr = int(left / right)
                stack.append(opr)

            else:
                stack.append(int(token))

        return stack[0]
