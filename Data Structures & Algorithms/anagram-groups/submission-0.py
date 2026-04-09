class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l=[]
        map={}
        for str in strs:
            sorted_str=sorted(str)
            sorted_str="".join(sorted_str)
            if sorted_str not in map:
                map[sorted_str]=[str]
            else:
                map[sorted_str].append(str)
        for key in map:
            l.append(map[key])
        return l
