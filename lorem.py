#!/usr/bin/env python3
"""lorem - Generate Lorem Ipsum placeholder text. Zero deps."""
import sys, random

WORDS = "lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur excepteur sint occaecat cupidatat non proident sunt in culpa qui officia deserunt mollit anim id est laborum".split()

def sentence(min_w=5, max_w=15):
    n = random.randint(min_w, max_w)
    s = " ".join(random.choice(WORDS) for _ in range(n))
    return s[0].upper() + s[1:] + "."

def paragraph(min_s=3, max_s=7):
    return " ".join(sentence() for _ in range(random.randint(min_s, max_s)))

def main():
    import argparse
    p = argparse.ArgumentParser(description="Lorem Ipsum generator")
    p.add_argument("-p", "--paragraphs", type=int, default=1)
    p.add_argument("-s", "--sentences", type=int, default=0)
    p.add_argument("-w", "--words", type=int, default=0)
    args = p.parse_args()
    if args.words:
        print(" ".join(random.choice(WORDS) for _ in range(args.words)))
    elif args.sentences:
        print(" ".join(sentence() for _ in range(args.sentences)))
    else:
        print("\n\n".join(paragraph() for _ in range(args.paragraphs)))

if __name__ == "__main__":
    main()
