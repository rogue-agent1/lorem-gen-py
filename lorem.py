#!/usr/bin/env python3
"""Lorem ipsum and placeholder text generator."""
import sys, random

LOREM = "Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua Ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur Excepteur sint occaecat cupidatat non proident sunt in culpa qui officia deserunt mollit anim id est laborum".split()

def words(n=50, seed=None):
    if seed: random.seed(seed)
    return ' '.join(random.choice(LOREM) for _ in range(n))

def sentences(n=5, seed=None):
    if seed: random.seed(seed)
    result = []
    for _ in range(n):
        length = random.randint(5, 15)
        s = ' '.join(random.choice(LOREM) for _ in range(length))
        result.append(s[0].upper() + s[1:] + '.')
    return ' '.join(result)

def paragraphs(n=3, seed=None):
    return '\n\n'.join(sentences(random.randint(3, 7), seed) for _ in range(n))

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('mode', nargs='?', choices=['words','sentences','paragraphs'], default='paragraphs')
    p.add_argument('-n', '--count', type=int, default=3)
    p.add_argument('-s', '--seed', type=int)
    p.add_argument('--json', action='store_true')
    args = p.parse_args()
    fn = {'words': words, 'sentences': sentences, 'paragraphs': paragraphs}[args.mode]
    result = fn(args.count, args.seed)
    if args.json:
        import json; print(json.dumps({'text': result, 'mode': args.mode, 'count': args.count}))
    else:
        print(result)
