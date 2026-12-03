class Solution(object):
    def uniquePaths(self, m, n):
        dq=[[-1 for _ in range(n)]for _ in range(m)]
        dq[0][0]=1
        for i in range(m):
            for j in range(n):
                if i==0 and j==0:
                    continue 
                if i>0:
                    up=dq[i-1][j]
                else:
                    up=0
                if j>0:
                    left=dq[i][j-1]
                else:
                    left=0
                dq[i][j]=up+left
        return dq[m-1][n-1]