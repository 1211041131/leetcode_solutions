class Solution(object):
    def fib(self, n):
        dq=[-1]*(n+1)
        for i in range(n+1):
            if i<1:
                dq[i]=0
            elif i<2:
                dq[i]=1
            else:
                dq[i]=dq[i-1]+dq[i-2]
        return dq[n]