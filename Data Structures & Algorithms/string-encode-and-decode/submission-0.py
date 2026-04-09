class Solution:

    def encode(self, strs: List[str]) -> str:
        code=""
        for i, s in enumerate(strs):
            code+=(s+"*/*/")
        return code
    def decode(self, s: str) -> List[str]:
        l=s.split("*/*/")
        return l[:-1]