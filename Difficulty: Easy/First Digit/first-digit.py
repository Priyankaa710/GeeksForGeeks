class Solution:
    def firstDigit(self, n: int) -> int:
       # code here
      while n>=10:
          n=n//10
      return n
          