
class Solution(object):
    def solve(self,i,j1,j2,grid,dq,n,m):
        if j1>=m or j2>=m or j1<0 or j2<0:
            return float("-inf")

        if i==n:
            return 0

        if dq[i][j1][j2]!=-1:
            return dq[i][j1][j2]

        maxi=float("-inf")

        for new_j1 in range(-1,2):
            for new_j2 in range(-1,2):
                if j1==j2:
                    ans=grid[i][j1]+self.solve(i+1,j1+new_j1,j2+new_j2,grid,dq,n,m)
                else:
                    ans=grid[i][j1]+grid[i][j2]+self.solve(i+1,j1+new_j1,j2+new_j2,grid,dq,n,m)

                maxi=max(maxi,ans)

        dq[i][j1][j2]=maxi
        return maxi

    def cherryPickup(self, grid):
        n=len(grid)
        m=len(grid[0])

        dq=[[[-1 for _ in range(m)] for _ in range(m)] for _ in range(n)]

        return self.solve(0,0,m-1,grid,dq,n,m)
