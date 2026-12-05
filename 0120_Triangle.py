class Solution(object):
    def minimumTotal(self, triangle):
        n=len(triangle)
        dq=[[-1]*n]*n
        for j in range(n):
            dq[n-1][j]=triangle[n-1][j]
        for i in range(n-2,-1,-1):
            for j in range(0,i+1):
                up=triangle[i][j]+dq[i+1][j]
                down_left=triangle[i][j]+dq[i+1][j+1]
                dq[i][j]=min(up,down_left)
            
        return dq[0][0]
