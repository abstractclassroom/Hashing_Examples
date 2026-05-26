"""
Example of hashing files with multiple algorithms.
Usage:
    python hashing_examples.py <file1> [<file2> ...]
"""

import hashlib
import sys
from typing import Dict


def file_hashes(path: str) -> Dict[str, str]:
    h_md5 = hashlib.md5()
    h_sha1 = hashlib.sha1()
    h_sha256 = hashlib.sha256()
    h_sha512 = hashlib.sha512()

    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h_md5.update(chunk)
            h_sha1.update(chunk)
            h_sha256.update(chunk)
            h_sha512.update(chunk)

    return {
        "md5": h_md5.hexdigest(),
        "sha1": h_sha1.hexdigest(),
        "sha256": h_sha256.hexdigest(),
        "sha512": h_sha512.hexdigest(),
    }


def main() -> int:
    files = sys.argv[1:]
    if not files:
        print(__doc__.strip(), file=sys.stderr)
        return 2

    ok = True
    for i, path in enumerate(files):
        if i:
            print()

        try:
            d = file_hashes(path)
        except OSError as e:
            ok = False
            print(f"Error: {path}: {e}", file=sys.stderr)
            continue

        print(f"File: {path}")
        print(f"MD5: {d['md5']}")
        print(f"SHA-1: {d['sha1']}")
        print(f"SHA-256: {d['sha256']}")
        print(f"SHA-512: {d['sha512']}")

    return 0 if ok else 3


if __name__ == "__main__":
    raise SystemExit(main())




