"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

a = int(input())
a = list(map(int, input(). split()))

m = 0
c = 0

for x in a:
    if x > m:
      c += 1
      m = x

print(c)
