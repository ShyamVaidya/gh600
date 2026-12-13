"""Verify that a module file and matching pytest file exist and follow basic rules."""

import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python check_module.py <src_file> <test_file>", file=sys.stderr)
        return 2

    src_path, test_path = Path(sys.argv[1]), Path(sys.argv[2])
    if not src_path.is_file() or not test_path.is_file():
        print(f"Missing expected file: {src_path} or {test_path}", file=sys.stderr)
        return 1

    src_text = src_path.read_text(encoding="utf-8")
    if "ValueError" not in src_text:
        print(f"Warning: {src_path} does not raise ValueError", file=sys.stderr)
        return 1

    print(f"OK: {src_path} and {test_path} passed structure checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())