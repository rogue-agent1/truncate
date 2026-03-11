#!/usr/bin/env python3
"""truncate - Truncate lines to length with ellipsis. Zero deps."""
import sys
def main():
    n=int(sys.argv[1]) if len(sys.argv)>1 else 80
    for line in sys.stdin:
        l=line.rstrip();print(l[:n-3]+"..." if len(l)>n else l)
if __name__=="__main__":main()
