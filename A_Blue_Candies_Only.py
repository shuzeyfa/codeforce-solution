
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
    s = getStr()
    
    ans = s.count('B')
    
    ind = 0
    
    while ind < n:
        
        if s[ind] == 'B':
            ind += 1
            continue
        
        count = 0
        while ind < n and s[ind] == 'R':
            count += 1
            ind += 1
        
        
        ans += (count // 2)
    print(ans)
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()