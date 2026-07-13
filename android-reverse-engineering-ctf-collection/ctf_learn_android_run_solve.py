#!/usr/bin/env python3

import re
from pathlib import Path

BASE_DIR = Path(".").resolve()
SOURCES_DIR = BASE_DIR / "out" / "sources"
LAUNCHER_FILE = SOURCES_DIR / "android" / "support" / "constraint" / "BsdFKBmxbpWmGnzYUKFl.java"
THREADS_DIR = SOURCES_DIR / "de" / "vidar" / "run" / "a"

def extract_thread_order(text):
    pattern = re.compile(r'\.add\(\s*new\s+([A-Za-z0-9_$.]+)\s*\(\s*randomAccessFile\s*\)\s*\)\s*;')
    return [m.group(1).split(".")[-1] for m in pattern.finditer(text)]

def decode_char(s):
    s = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), s)
    s = s.replace(r"\n", "\n").replace(r"\r", "\r").replace(r"\t", "\t")
    s = s.replace(r"\'", "'").replace(r'\"', '"').replace(r"\\", "\\")
    return s

def extract_data(text):
    c = re.search(r'private\s+char\s+\w+\s*=\s*\'((?:\\.|[^\'])*)\'', text)
    t = re.search(r'private\s+long\s+\w+\s*=\s*(\d+)', text)
    if not c or not t:
        return None
    return decode_char(c.group(1)), int(t.group(1))

def caesar(s, shift):
    out = []
    for ch in s:
        if 'a' <= ch <= 'z':
            out.append(chr((ord(ch) - 97 + shift) % 26 + 97))
        elif 'A' <= ch <= 'Z':
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return ''.join(out)

def find_flag(s):
    m = re.search(r'FLAG\{[^}]+\}|flag\{[^}]+\}', s)
    return m.group(0) if m else None

launcher = LAUNCHER_FILE.read_text(errors="ignore")
order = extract_thread_order(launcher)

data = []
for cls in order:
    f = THREADS_DIR / f"{cls}.java"
    if not f.exists():
        continue
    txt = f.read_text(errors="ignore")
    d = extract_data(txt)
    if d:
        ch, t = d
        data.append((t, ch))

data.sort()

print("discovered fragments:")
for t, ch in data:
    print(f"{t}: {repr(ch)}")

cipher = ''.join(ch for _, ch in data)
plain = caesar(cipher, 4)

print("\ndiscovered full text:")
print(plain)

print("\nflag:")
print(find_flag(plain) or "not found")
