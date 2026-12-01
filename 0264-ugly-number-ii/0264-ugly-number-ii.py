class Solution:
    def nthUglyNumber(self, n: int) -> int:
        if n==1:
            return 1
        dp=[0]*n
        dp[0]=1
        p2=0
        p3=0
        p5=0
        for i in range(1,len(dp)):
            a=dp[p2]*2
            b=dp[p3]*3
            c=dp[p5]*5
            ne_ugly=min(a,b,c)
            if ne_ugly==a:
                p2+=1
            if ne_ugly==b:
                p3+=1
            if ne_ugly==c:
                p5+=1       
            dp[i]=ne_ugly
        return dp[-1]