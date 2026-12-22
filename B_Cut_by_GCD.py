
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
    a, b = getIntList()
    
    if a == b:
        print(-1)
        return
    
    ans = 10**18
    
    def check(x, y):
        
        nonlocal ans
        
        d = 2
        while d*d <= x:
            
            if x%d == 0:
                count = 0
                while x%d == 0:
                    x //=d
                    count += 1
                county = 0
                temp = y
                while temp%d == 0:
                    temp //= d
                    county += 1
                if count != county:
                    ans = min(ans, d ** (min(count, county) + 1))
            d += 1 if d == 2 else 2
        
        
        if x > 1:
            county = 0
            while y%x == 0:
                y //= x
                county += 1
            if 1 != county:
                ans = min(ans, x ** (min(1, county) + 1))
    check(a, b)
    check(b, a)
    print(ans)
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()