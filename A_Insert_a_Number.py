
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
    n, k = getIntList()
    l = getIntList()
    
    ans = []
    
    for i in range(1, n + 1):
        
        val = 0
        
        for j in range(i + 1):
            cur = l[:j] + [k] + l[j:i]
            maxx = 0
            cost = 0
            for value in cur:
                maxx = max(maxx, value)
                cost += maxx
            if cost > val:
                val = cost
                
        ans.append(val)
    print(*ans)
    
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()