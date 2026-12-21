#!/usr/bin/env python3
import sys

params = sys.argv[1:]
if len(params) == 0:
    print("none")
else:
    for param in params:
        if param.endswith("ism"):
            print(param)
        else:
            print(param + "ism")