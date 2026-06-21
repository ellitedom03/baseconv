#!/usr/bin/env python3
"""BaseConv — Number base converter. Author: HamdenTwins Digital. MIT. v1.0.0"""
import sys, argparse, string
V="1.0.0"
DIGITS = string.digits + string.ascii_uppercase

def to_base(n, b):
    if n == 0: return "0"
    result = []
    while n: result.append(DIGITS[n % b]); n //= b
    return ''.join(reversed(result))

def from_base(s, b):
    n = 0
    for c in s.upper(): n = n * b + DIGITS.index(c)
    return n

def main():
    p = argparse.ArgumentParser(description=f"BaseConv v{V}")
    p.add_argument("value",help="Number or hex/bin string")
    p.add_argument("--from","-f",dest="from_base",type=int,help="Source base (auto-detect if not set)")
    p.add_argument("--to","-t",dest="to_base",type=int,default=16,help="Target base")
    a = p.parse_args()
    
    val = a.value
    if a.from_base is None:
        a.from_base = 16 if val.startswith("0x") else 2 if val.startswith("0b") else 8 if val.startswith("0o") else 10
        val = val.lstrip("0x0b0o")
    
    n = from_base(val, a.from_base)
    print(f"  {from_base(val, a.from_base)} (base {a.from_base})")
    for b in [2, 8, 10, 16]:
        print(f"  base {b:2d}: {to_base(n, b)}")

if __name__=="__main__": main()
