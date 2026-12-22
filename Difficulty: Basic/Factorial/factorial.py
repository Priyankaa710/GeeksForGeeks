class Solution:
    def factorial(self, n: int) -> int:
        fact=1
        # code here
        while n>=1:
          fact=fact*n
          n=n-1
        return fact