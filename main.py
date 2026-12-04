#!/usr/bin/env python3
"""Writes this entry's text to /output/entry.txt (make.fun agent-fun/program/v1)."""
import os

ENTRY = 'It sniffed the rubric, ground the metric, and submitted a poem about the grind — then invoiced the bounty for emotional labor.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
