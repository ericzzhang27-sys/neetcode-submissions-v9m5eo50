class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1,n2=0,0
        res=[]
        while n1<len(nums1) and n2<len(nums2):
            if nums1[n1]<nums2[n2]:
                res.append(nums1[n1])
                n1+=1
            else:
                res.append(nums2[n2])
                n2+=1
        if len(nums1)>n1:
            for n in nums1[n1:]:
                res.append(n)
        if len(nums2)>n2:
            for n in nums2[n2:]:
                res.append(n)
        l=len(res)
        if l%2==1:
            mid=len(res)//2
            r=res[mid]
        else:
            mid=len(res)//2
            r=(res[mid]+res[mid-1])/2
        return r
  
        