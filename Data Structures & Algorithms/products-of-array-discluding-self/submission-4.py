class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        z_count=0
        total=0
        l=[]
        for num in nums:
            if num==0:
                z_count+=1
                continue
            if total==0:
                total=num
            else:
                total=int(total*num)
        for num in nums:
            if z_count==1 and num==0:
                l.append(total)  
            elif z_count==1:
                l.append(0)
            elif z_count>1:
                l.append(0)
            else:
                nt=int(total/num)
                l.append(nt)
        return l
            
        