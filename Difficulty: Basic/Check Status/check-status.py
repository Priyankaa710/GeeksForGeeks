class Solution:
    def checkStatus(self, a: int, b: int, flag: int) -> bool:
        # code here
        
        if a<0 and b<0:
            if flag==1:
                return True
            else:
                return False
        elif a>=0 and b<0:
            if flag==0:
               return True
            else:
                return False
        elif a<0 and b>=0:
            if flag==0:
               return True
            else:
                return False
        else:
            return False
        
        
        