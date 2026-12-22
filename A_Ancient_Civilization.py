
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
    n, x = getIntList()
    l = getIntList()
    
    val = [[0,0] for i in range(x)]
    
    for i in l:
        value = i
        ind = 0
        
        for j in range(x):
            rem = value%2 if value > 0 else 0
            val[ind][rem] += 1
            ind += 1
            value //= 2
    
    ans = 0
    ind = 0
    
    for zero, one in val:
        if one >= zero:
            ans += (2 ** ind)
        ind += 1
    print(ans)
            
            
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()