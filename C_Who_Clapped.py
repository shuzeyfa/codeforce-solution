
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
t = getInt()

   
          
def solve():
    n = getInt()
    l = getIntList()
    
    for i in range(1, n):
        if abs(l[i] - l[i-1]) > 1:
            print(-1)
            return
    
    
    ans = 0
    for i in range(n):
        if i == 0 or l[i] <= l[i-1]:
            left = True
        else:
            left = False
        
        if i == n-1 or l[i] <= l[i+1]:
            right = True
        else:
            right = False
        
        if left and right:
            ans += 1
    print(ans)
            
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()