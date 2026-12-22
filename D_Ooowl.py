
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
    s = getStr()
    
    
    
    
    
    
    pref = [0]*(n + 1)
    for i in range(n):
        pref[i+1] = pref[i] + (1 if s[i] == 'o' else 0)
        
        
        
   
    l = [False]*(n + 1)
    for i in range(n - 1, -1, -1):
        l[i] = l[i+1] or (s[i] == 'l')
    
    
    
    
    ans = 0
    for j in range(n):  
        
        if s[j] == 'w':
            cost_w = 0 
        else:
            cost_w = 1
        
        
        if j + 1 >= n:
            continue
        
        if l[j + 1]:
            cost_l = 0 
        else:
            cost_l = 1
        
        if cost_w + cost_l > k:
            continue
        
        rem = k - cost_w - cost_l
        maxx = min(j, pref[j] + rem)
        
        if maxx >= 1:
            ans = max(ans, maxx + 2)
    
    print(ans)
        
    
    
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()