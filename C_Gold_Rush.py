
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
    
    if b > a:
        print('NO')
        return
    
    if a == b:
        print('YES')
        return
                           
    def check(num):
        
        if num == a:
            return True
        if num > a:
            return False
        
        
        
        first = False
        if num%2 == 0:
            first = check(num + (num//2))
        return check(num + num*2) | first
    
    if check(b):
        print('YES')
    else:
        print('NO')
        
                     
    
                      
    
for _ in range(t):
    solve()