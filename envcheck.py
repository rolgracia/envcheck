#!/usr/bin/env python3
"""envcheck - Validate a .env file against a .env.example template.

Reports keys that are missing, empty, or present but undocumented, so you
catch configuration drift before deploying. Exits non-zero on problems,
making it CI-friendly.

Usage:
    python envcheck.py
    python envcheck.py --env .env.production --example .env.example
    python envcheck.py --strict     # also fail on extra (undocumented) keys
"""
import argparse
import sys


def parse_env(path):
    """Return dict of KEY -> value from a dotenv-style file."""
    data = {}
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export "):]
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def check(env, example, strict):
    expected = set(example)
    actual = set(env)

    missing = sorted(expected - actual)
    empty = sorted(k for k in expected & actual if env[k] == "")
    extra = sorted(actual - expected)

    problems = bool(missing or empty or (strict and extra))

    if missing:
        print("Missing keys (in example, absent from env):")
        for k in missing:
            print(f"  - {k}")
    if empty:
        print("Empty keys (present but no value):")
        for k in empty:
            print(f"  - {k}")
    if extra:
        label = "Extra keys (undocumented" + (", FAIL" if strict else "" ) + "):"
        print(label)
        for k in extra:
            print(f"  - {k}")

    if not problems:
        print("OK: .env matches the template.")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate .env against .env.example.")
    parser.add_argument("--env", default=".env", help="Env file to validate")
    parser.add_argument("--example", default=".env.example", help="Template file")
    parser.add_argument("--strict", action="store_true",
                        help="Also fail when env has keys not in the template")
    args = parser.parse_args(argv)

    try:
        env = parse_env(args.env)
        example = parse_env(args.example)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    problems = check(env, example, args.strict)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
