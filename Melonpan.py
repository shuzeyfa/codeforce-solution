
import sys, os
import math
from collections import defaultdict, deque, Counter
from functools import lru_cache
from bisect import bisect_right, bisect_left
RANDOM = int.from_bytes(os.urandom(8), "big")
def getInt(): return int(sys.stdin.readline().strip())
def getStr(): return sys.stdin.readline().strip()
def getIntSeq(): return map(int, sys.stdin.readline().strip().split())
def getStrSeq(): return sys.stdin.readline().strip().split()
def getIntList(): return list(map(int, sys.stdin.readline().strip().split()))
def getStrList(): return list(sys.stdin.readline().strip().split())


t = 1
# t = getInt()

   
def solve():
    n = getInt()
    
    l = []
    
    for i in range(n):
        l.append(getIntList())
    
    distance = [[-1]*n for i in range(n)]
    
    q = deque([(0, 0)]) 
    distance[0][0] = 1
    
    directions = [(0, -1), (0, 1), (1, 0), (-1, 0)]
    
    while q:
        
        row, col = q.popleft()
        
        if row == n-1 and col == n-1:
            print(distance[row][col])
            return
        
        for r, c in directions:
            
            new_row, new_col = row+r, col+c
            
            if not (0 <= new_row < n and 0 <= new_col < n):
                continue
            
            if distance[new_row][new_col] != -1:
                continue
            
            if (row+col)%2 == 0:
                if l[new_row][new_col] < l[row][col]:
                    q.append((new_row, new_col))
                    distance[new_row][new_col] = distance[row][col] + 1
            else:
                if l[new_row][new_col] > l[row][col]:
                    q.append((new_row, new_col))
                    distance[new_row][new_col] = distance[row][col] + 1
                
                
    print(-1)

          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()