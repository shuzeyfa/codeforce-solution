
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
    
    a = getIntList()
    b = getIntList()
    
    minn = []
    maxx = []
    
    for i in range(n):
        minn.append(min(a[i], b[i]))
        maxx.append(max(a[i], b[i]))
    
    
    k = 0
    
    for i in range(n-1):
        if maxx[i] > minn[i+1]:
            k += 1
    # print(k)
    ans = pow(2, n-k, mod)
    print(ans)

          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()