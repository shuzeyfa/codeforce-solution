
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
    a, b = getIntList()
    
    if 2*a <= b:
        print(-1)
        return
    
    ans = 0
    count = 0
    
    while a > 0 and ans < b:
        ans += a
        a /= 2
        count += 1
    
    if ans >= b:
        print(count)
    else:
        print(-1)

          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()