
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
    
    ans = [b]
    
    while b > a:
        
        if b%2 == 0:
            b //= 2
        elif b%10 == 1:
            b //= 10
        else:
            break
        ans.append(b)
    
    ans.reverse()
    # print(ans)
    if ans[0] == a:
        print('YES')
        print(len(ans))
        print(*ans)
    else:
        print('NO')
            
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()