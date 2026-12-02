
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
    
    dif = [l[0]]
    
    for i in range(1, n):
        if l[i] != dif[-1]:
            dif.append(l[i])
    
    
    d = defaultdict(int)
    
    for i in range(1, len(dif)):
        if dif[i] != dif[i-1]:
            d[dif[i]] += 1
            d[dif[i-1]] += 1
    
    
    d2 = defaultdict(int)
    for i in range(1, len(dif) - 1):
        if dif[i-1] != dif[i+1]:
            d2[dif[i]] += 1
    
    leng = len(dif) - 1
    ans = leng
    
    for i in set(dif):
        cur = leng - d[i] + d2[i]
        ans = min(cur, ans)
    print(ans)
          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()