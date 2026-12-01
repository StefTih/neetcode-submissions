class Solution:
    def isValid(self,s: str) -> bool:
        listS = list(s)
        totalLen = len(listS)
        if totalLen%2 != 0:
            return False
        newList = []
        while listS:
            if listS[-1] == "[" and len(newList) != 0:
                if newList[-1] == "]":
                    newList.pop()
                    listS.pop()
                else:
                    return False
            elif listS[-1] == "(" and len(newList) != 0:
                if newList[-1] == ")":
                    newList.pop()
                    listS.pop()
                else:
                    return False
            elif listS[-1] == "{" and len(newList) != 0:
                if newList[-1] == "}":
                    newList.pop()
                    listS.pop()
                else:
                    return False
            elif listS[-1] == ")":
                newList.append(listS.pop())
            elif listS[-1] == "]":
                newList.append(listS.pop())
            elif listS[-1] == "}":
                newList.append(listS.pop())
            else:
                return False
            
        if len(newList)!=0:
            return False
        return True