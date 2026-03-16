#!/usr/bin/env python3
"""LRU cache with persistence."""
import json, argparse, os, collections
class LRU:
    def __init__(self, cap=100): self.cap = cap; self.data = collections.OrderedDict()
    def get(self, k):
        if k in self.data: self.data.move_to_end(k); return self.data[k]
        return None
    def put(self, k, v):
        if k in self.data: self.data.move_to_end(k)
        self.data[k] = v
        if len(self.data) > self.cap: self.data.popitem(last=False)
def main():
    p = argparse.ArgumentParser(); p.add_argument("--db", default="lru.json"); p.add_argument("--cap", type=int, default=100)
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("set"); a.add_argument("key"); a.add_argument("value")
    a = sub.add_parser("get"); a.add_argument("key")
    sub.add_parser("list"); sub.add_parser("stats")
    args = p.parse_args()
    lru = LRU(args.cap)
    if os.path.exists(args.db):
        d = json.load(open(args.db)); lru.data = collections.OrderedDict(d.get("data", [])); lru.cap = d.get("cap", args.cap)
    if args.cmd == "set":
        lru.put(args.key, args.value)
        json.dump({"cap": lru.cap, "data": list(lru.data.items())}, open(args.db, "w"))
    elif args.cmd == "get":
        v = lru.get(args.key); print(v if v else "miss")
        json.dump({"cap": lru.cap, "data": list(lru.data.items())}, open(args.db, "w"))
    elif args.cmd == "list":
        for k, v in lru.data.items(): print(f"{k}: {v}")
    elif args.cmd == "stats": print(f"Items: {len(lru.data)}/{lru.cap}")
if __name__ == "__main__": main()
