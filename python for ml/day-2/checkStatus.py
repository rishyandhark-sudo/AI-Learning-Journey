class Solution:
    def checkStatus(self, a: int, b: int, flag: int) -> bool:
        # code here
        return (a<0 and b<0 and flag==1) or ((a>=0) != (b>=0) and flag==0); 
        
