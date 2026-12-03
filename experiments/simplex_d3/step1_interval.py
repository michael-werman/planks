#!/usr/bin/env python3
"""Interval check for the addendum of local_lemma.md (mpmath iv, 50 digits; arcsin(x) = atan2(x, sqrt(1-x^2))):
h(3/5) = pi - 3 arcsin(s + 3/5) - 5 arcsin(s - 3/5) > 0 and M_1, s = sin(pi/8). Not a certificate in the sense of
certificates/; an interval evaluation of two numbers. Usage: python3 step1_interval.py"""
from mpmath import iv
iv.dps = 50
asin = lambda x: iv.atan2(x, iv.sqrt(1 - x * x))
s = iv.sin(iv.pi / 8); M = iv.mpf('0.6')
print('8 arcsin s - pi contains 0:', 0 in (8 * asin(s) - iv.pi))
print('h(3/5) =', iv.pi - 3 * asin(s + M) - 5 * asin(s - M))
print('M_1 =', (-68 * s + iv.sqrt((68 * s) ** 2 + 1024 * (1 - s ** 2))) / 32, '  1 - s =', 1 - s)
