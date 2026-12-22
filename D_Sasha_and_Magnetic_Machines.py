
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
    l = getIntList()
    
    ans = sum(l)
    summ = sum(l)
    minn = min(l)
    
    for i in l:
        
        d = 2
        for val in range(2, i+1):
            if i%val != 0:
                continue
            
            new = summ - minn - i + (i // val) + (minn*val)
            ans = min(ans, new)
            
            other = i // val
            if other != val and other != 1:
                new = summ - minn - i + (i // other) + (minn*other)
                ans = min(ans, new)

    print(ans)
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()