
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
    s = getStr()
    
    one = s.count("1")
    zero = s.count("0")
    
    minn = float("inf")
    maxx = float("-inf")
    
    cur = False
    
    for i in range(len(s)):
        
        zero, one = one, zero
        char = s[i]
        if cur:
            if char == "1":
                char = "0"
            else:
                char = "1"
        
        
        if char == "1":
            zero -= 1
            one += 1
        else:
            one -= 1
            zero += 1
        
        cur = not cur
        minn = min(one, minn)
        maxx = max(one, maxx)
    print(minn, maxx)

          
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()