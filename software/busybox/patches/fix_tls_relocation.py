#!/usr/bin/env python3

import struct
from pathlib import Path

# Original corrupted instruction sequence, with surrounding
# instructions included to identify the correct location.
old = struct.pack(
    "<6I",
    0xe9e10000,
    0xea81001c,
    0x00000000,
    0x00440000,
    0xb60f0008,
    0x30210020,
)

# Corrected instruction sequence
new = struct.pack(
    "<6I",
    0xe9e10000,
    0xea81001c,
    0xb0000000,
    0x30630044,
    0xb60f0008,
    0x30210020,
)

for filename in ["busybox", "busybox_unstripped"]:

    path = Path(filename)
    data = path.read_bytes()

    count = data.count(old)

    if count != 1:
        print(f"{filename}: expected 1 match, found {count}")
        print("Skipping patch.")
        continue

    offset = data.index(old)

    print(f"{filename}:")
    print(f"  Instruction file offset: 0x{offset + 8:08x}")
    print("  0x00000000 -> 0xb0000000")
    print("  0x00440000 -> 0x30630044")

    data = data.replace(old, new, 1)

    path.write_bytes(data)

    print("  Patch applied successfully.")
