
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
    a, d, l, r, k = getIntList()
    
    ans = 0
    
    while k > 1:
        
        if l <= a <= r:
            a = r + 1 + d
        else:
            a = a + d
        k -= 1
        
    if l <= a <= r:
        a = r + 1
    
    print(a)
             
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()