class Solution:
    def myPow(self, x: float, n: int) -> float:
        #your code goes here
        if n == 0:
            return 1
        if n<0:
            return 1/self.myPow(x,-n)

        half = self.myPow(x,n//2)
        if n % 2 == 0:#If n is even
                
            return half*half
        else:#if n is odd
            return x*half*half
    