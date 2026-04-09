class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i, token in enumerate(tokens):
            if token.isnumeric() or len(token)>1:
                stack.append(int(token))
            if token=="+":
                n1=stack.pop()
                n2=stack.pop()
                stack.insert(i-2,n1+n2)
            elif token=="*":
                n1=stack.pop()
                n2=stack.pop()
                stack.insert(i-2,n1*n2)
            elif token=="-":
                n1=stack.pop()
                n2=stack.pop()
                stack.insert(i-2,n2-n1)
            elif token=="/":
                n1=stack.pop()
                n2=stack.pop()
                stack.insert(i-2,int(n2/n1))
        return stack[0]