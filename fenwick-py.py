#!/usr/bin/env python3
"""Fenwick (Binary Indexed) tree for prefix sums."""
import argparse
class Fenwick:
    def __init__(s,n): s.n=n;s.tree=[0]*(n+1)
    def update(s,i,delta):
        while i<=s.n: s.tree[i]+=delta; i+=i&(-i)
    def query(s,i):
        r=0
        while i>0: r+=s.tree[i]; i-=i&(-i)
        return r
    def range_query(s,l,r): return s.query(r)-(s.query(l-1) if l>1 else 0)
def main():
    p=argparse.ArgumentParser();p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        f=Fenwick(8)
        for i,v in enumerate([3,2,4,5,1,1,5,3],1): f.update(i,v)
        print("Prefix sum [1..5]:",f.query(5))
        print("Range sum [2..6]:",f.range_query(2,6))
if __name__=="__main__": main()
