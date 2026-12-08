class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        value = 0
        xVal = None
        yVal = []
        while tokens:
            value = tokens.pop(0)
            if value == "+":
                xVal = yVal.pop() + yVal.pop()
                yVal.append(xVal)
            elif value == "-":
                xVal = yVal.pop()
                xVal = yVal.pop() - xVal
                yVal.append(xVal)
            elif value == "*":
                xVal = yVal.pop() * yVal.pop()
                yVal.append(xVal)
            elif value == "/":
                xVal = yVal.pop()
                xVal = yVal.pop() / xVal
                yVal.append(int(xVal))
            else:
                yVal.append(int(value))
        return yVal.pop()