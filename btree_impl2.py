#!/usr/bin/env python3
"""B+Tree — leaf-linked index structure used in databases."""
import sys

class BPlusLeaf:
    def __init__(self, order): self.keys=[]; self.values=[]; self.next=None; self.order=order
    def is_full(self): return len(self.keys) >= self.order

class BPlusInternal:
    def __init__(self, order): self.keys=[]; self.children=[]; self.order=order
    def is_full(self): return len(self.keys) >= self.order

class BPlusTree:
    def __init__(self, order=4):
        self.order = order; self.root = BPlusLeaf(order)
    def search(self, key):
        node = self.root
        while isinstance(node, BPlusInternal):
            i = 0
            while i < len(node.keys) and key >= node.keys[i]: i += 1
            node = node.children[i]
        for i, k in enumerate(node.keys):
            if k == key: return node.values[i]
        return None
    def insert(self, key, value):
        leaf = self._find_leaf(key)
        i = 0
        while i < len(leaf.keys) and leaf.keys[i] < key: i += 1
        if i < len(leaf.keys) and leaf.keys[i] == key:
            leaf.values[i] = value; return
        leaf.keys.insert(i, key); leaf.values.insert(i, value)
        if leaf.is_full(): self._split_leaf(leaf)
    def _find_leaf(self, key):
        node = self.root
        while isinstance(node, BPlusInternal):
            i = 0
            while i < len(node.keys) and key >= node.keys[i]: i += 1
            node = node.children[i]
        return node
    def _split_leaf(self, leaf):
        mid = len(leaf.keys) // 2
        new_leaf = BPlusLeaf(self.order)
        new_leaf.keys = leaf.keys[mid:]; new_leaf.values = leaf.values[mid:]
        new_leaf.next = leaf.next; leaf.next = new_leaf
        leaf.keys = leaf.keys[:mid]; leaf.values = leaf.values[:mid]
        if leaf == self.root:
            new_root = BPlusInternal(self.order)
            new_root.keys = [new_leaf.keys[0]]
            new_root.children = [leaf, new_leaf]
            self.root = new_root
    def range_scan(self, lo, hi):
        leaf = self._find_leaf(lo); results = []
        while leaf:
            for i, k in enumerate(leaf.keys):
                if lo <= k <= hi: results.append((k, leaf.values[i]))
                elif k > hi: return results
            leaf = leaf.next
        return results

def main():
    tree = BPlusTree(4)
    for i in [5,15,25,35,45,10,20,30,40,50,3,7,12,18]: tree.insert(i, f"val_{i}")
    print(f"Search 15: {tree.search(15)}")
    print(f"Search 99: {tree.search(99)}")
    print(f"Range [10,35]: {tree.range_scan(10, 35)}")

if __name__ == "__main__": main()
