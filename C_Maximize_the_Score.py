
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

   
mod = 998244353      
def solve():
    n = getInt()
    l = getIntList()
    
    dp = [0]*(2*n + 1)
    
    ind = [-1]*n
    
    for i in range(1, 2*n+1):
        
        index = ind[l[i-1]-1]
        if index == -1:
            ind[l[i-1]-1] = i
            index = i
        
        single = dp[i-1] + 1
        pair = dp[index-1] + ((i - index + 1) ** 2)
        
        dp[i] = max(single, pair)
    
    print(dp[-1])

          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()