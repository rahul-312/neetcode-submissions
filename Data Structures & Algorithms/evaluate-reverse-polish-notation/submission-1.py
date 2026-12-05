class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #with BF approach i am hitting TLE
        # while len(tokens) > 1:
        #     for i in range(len(tokens)):

        #         if tokens[i] in {"+", "-", "*", "/"}:

        #             a = int(tokens[i - 2])
        #             b = int(tokens[i - 1])

        #             if tokens[i] == "+":
        #                 result = a + b

        #             elif tokens[i] == "-":
        #                 result = a - b

        #             elif tokens[i] == "*":
        #                 result = a * b

        #             else:
        #                 result = int(a / b)

        #             tokens[i - 2:i + 1] = [str(result)]
        #             break

        # return int(tokens[0])
        stack = []

        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)

                elif token == "-":
                    stack.append(a - b)

                elif token == "*":
                    stack.append(a * b)

                elif token == "/":
                    stack.append(int(a / b))

            else:
                stack.append(int(token))

        return stack.pop()