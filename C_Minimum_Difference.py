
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
    
    ans = [i for i in range(1, n+1)]
    if sum(ans) > k:
        print(-1)
        return
    
    rem = k - sum(ans)
    q = rem // n
    rem -= (n*q)
    
    
    for i in range(n):
        ans[i] += q
    
    if rem%n != 0:
        ind = -1
        
        while rem > 0:
            ans[ind] += 1
            ind -= 1
            rem -= 1
    print(*ans)
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()