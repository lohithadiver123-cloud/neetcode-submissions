class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in range(len(s)):
            if s[i] in ['(','[','{']:
                stack.append(s[i])
            elif s[i] in [')','}',']']:
                if not stack:
                    return False
                elif stack[-1]=='(' and s[i]==')':
                    stack.pop()
                elif stack[-1]=='{' and s[i]=='}':
                    stack.pop()
                elif stack[-1]=='[' and s[i]==']':
                    stack.pop()  
                else :
                    return False
        if len(stack)==0:            
            return True
        else:
            return False    

    






                 
                   