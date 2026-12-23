class Solution:
    def getEvenCharacters(self, s: str) -> str:
        result =""
        # code here
        for i in range(len(s)):
            if i%2==0:
                result +=s[i]
        return result