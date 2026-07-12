#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# roman_converter.py
# Конвертер арабских чисел в римские и обратно.

import argparse

def to_roman(n):
    if not 1 <= n <= 3999:
        raise ValueError("число должно быть от 1 до 3999")
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    sym = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    roman = ""
    for i in range(len(val)):
        while n >= val[i]:
            roman += sym[i]
            n -= val[i]
    return roman

def from_roman(s):
    roman_map = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    prev = 0
    for ch in reversed(s):
        curr = roman_map[ch]
        if curr < prev:
            total -= curr
        else:
            total += curr
        prev = curr
    return total

def main():
    parser = argparse.ArgumentParser(description="конвертер римских чисел")
    parser.add_argument("value", help="число (арабское или римское)")
    args = parser.parse_args()

    if args.value.isdigit():
        try:
            print(to_roman(int(args.value)))
        except ValueError as e:
            print(e)
    else:
        try:
            print(from_roman(args.value.upper()))
        except KeyError:
            print("неверное римское число")

if __name__ == "__main__":
    main()
