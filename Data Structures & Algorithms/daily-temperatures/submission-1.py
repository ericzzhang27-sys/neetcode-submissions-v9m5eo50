class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        res=[0]*len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temp>stack[-1][0]:
                s_temp,s_i=stack.pop()
                res[s_i]=i-s_i
            stack.append((temp,i))
        return res