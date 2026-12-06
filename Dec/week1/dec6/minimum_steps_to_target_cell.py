from collections import deque
class Solution(object):
    def bfs(self,grid,target,i_b,e_r,e_c):

        q = deque()
        q.append((e_r,e_c))
        directions = [(0,-1),(1,0),(0,1),(-1,0)]
        cost =0
        visited = set()
        while q:
            cost +=1
            for _ in range(len(q)):
                cr,cc = q.popleft()
                if cr == target[0] and cc == target[1]:
                    return cost 
            
                v = i_b[grid[cr][cc]]
                for i in range(4):
                    if v[i]=="1":
                        (ar,ac) = directions[i]
                        nr , nc = cr+ar , cc+ac
                        if 0<=nr<len(grid) and 0<=nc<len(grid[0]) and (nr,nc) not in visited:
                            q.append((nr,nc))
                            visited.add((cr,cc))
        return -1
    def minStepsToTarget(self, grid, target):

        int_bin = {}
        for i in range(16):
            int_bin[i] = bin(i)[2:].zfill(4)

        r = len(grid)
        c = len(grid[0])

        e_r= -1
        e_c = -1
        for i in range(c):
            currt = grid[0][i]
            currb = grid[r-1][i]
            t = int_bin[currt]
            b = int_bin[currb]
            if t[3]=="1":
                e_r = 0
                e_c = i
            elif b[1]=="1":
                e_r=r-1
                e_c=i
        for j in range(r):
            cl = grid[j][0]
            cr = grid[j][c-1]
            ll = int_bin[cl]
            rr = int_bin[cr]
            if ll[0]=="1":
                e_r = j
                e_c = 0
            elif rr[2]=="1":
                e_r = j
                e_c = r-1
        cost = 1
        if e_r==-1 or e_c==-1:
            return -1

        return self.bfs(grid,target,int_bin,e_r,e_c)

s = Solution()
print(s.minStepsToTarget(grid =[6,1[[1]], target = [1,1]))