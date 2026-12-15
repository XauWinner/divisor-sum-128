import os
from math import gcd, isqrt
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
cache = {}
def is_prime(n):
  if n < 2:
    return False
  for p in SMALL:
    if n % p == 0:
      return n == p
  s = ((n - 1) & (1 - n)).bit_length() - 1
  d = (n - 1) >> s
  for a in BASES:
    if a % n == 0:
      continue
    x = pow(a, d, n)
    if x in (1, n - 1):
      continue
    for _ in range(s - 1):
      x = x * x % n
      if x == n - 1:
        break
    else:
      return False
  return True
def rho(n):
  c = 1
  while True:
    y = ys = x = c + 1
    r = q = g = 1
    while g == 1:
      x = y
      for _ in range(r):
        y = (y * y + c) % n
      k = 0
      while k < r and g == 1:
        ys = y
        for _ in range(min(128, r - k)):
          y = (y * y + c) % n
          q = q * abs(x - y) % n
        g = gcd(q, n)
        k += 128
      r *= 2
    if g == n:
      g = 1
      while g == 1:
        ys = (ys * ys + c) % n
        g = gcd(abs(x - ys), n)
    if g != n:
      return g
    c += 1
def sigma(n):
  if n in cache:
    return cache[n]
  counts = {}
  stack = [n]
  while stack:
    x = stack.pop()
    for p in SMALL:
      if p * p > x:
        break
      while x % p == 0:
        counts[p] = counts.get(p, 0) + 1
        x //= p
    if x == 1:
      continue
    if is_prime(x):
      counts[x] = counts.get(x, 0) + 1
      continue
    r = isqrt(x)
    if r * r == x:
      stack.extend((r, r))
      continue
    d = rho(x)
    stack.extend((d, x // d))
  total = 1
  for p, e in counts.items():
    total *= (p ** (e + 1) - 1) // (p - 1)
  cache[n] = total
  return total
in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
data = open(os.path.join(in_dir, name)).read().split()
values = list(map(int, data[1:1 + int(data[0])]))
os.makedirs(out_dir, exist_ok=True)
out = open(os.path.join(out_dir, name[:-3] + ".out"), "w")
out.write("\n".join(str(sigma(v)) for v in values) + "\n")
out.close()
