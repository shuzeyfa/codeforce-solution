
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
    
    row, col = getIntList()
    
    if row == 2 or col == 2:
        print("*")
        return

    maxx = max(row, col)
    
    if maxx < 5:
        if row == col:
            print("*")
        else:
            print(1, 1)
    else:
        if min(row, col) == 4:
            print(1, 1)
        elif row >= col:
            print(1, 2)
        else:
            print(2, 1)
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()