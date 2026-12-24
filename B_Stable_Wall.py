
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
    n, m = getIntList()
    l = []
    for i in range(n):
        l.append(getStr())
    
    val = []
    
    for i in range(n):
        temp = l[i].count("#")
        val.append((temp, i))
    
    val.sort(key=lambda x:x[0],reverse=True)
    string = ["#"]*n
    # print(val)
    i = 0
    for temp, ind in val:
        string[i] = l[ind]
        i += 1
    
    for j in range(m):
        
        ind = 0
        
        while ind < n and string[ind][j] == "#":
            ind += 1
        
        while ind < n:
            if string[ind][j] == "#":
                print("NO")
                return
            ind += 1
    print("YES")
             
            
               
     
                             
    
        
                     
    
                      
    
for _ in range(t):
    solve()