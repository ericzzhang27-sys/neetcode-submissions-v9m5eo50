class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        map={}
        stack=[]
        time=[]
        res=0
        if position:
            res=1
        
        for i in range(len(speed)):
            time.append((position[i],(target-position[i])/speed[i]))
        time.sort(reverse= True)
        for i in range(len(time)-1):
            if time[i][1]==time[i+1][1] or time[i][1]>time[i+1][1] or (stack and stack[0]>time[i+1][1]):
                stack.append(time[i][1])
            else:
                res+=1
                stack=[]
                stack.append(time[i+1][1])
        return res
