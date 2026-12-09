class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        n=len(columnTitle)-1
        result=0
        for ch in columnTitle:
            value=ord(ch)-64
            result=result+value*int(pow(26,n))
            n=n-1
        return result