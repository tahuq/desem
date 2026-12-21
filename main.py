"""Gps strip checks for image metadata (python, single file, no dependencies)"""
import sys

def parse_tags(text: str) -> list[tuple[int, str, str]]:
    """Read 'Name: value' lines as printed by metadata dump tools. Returns (line, name, value)."""
    tags = []
    for no, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        name, sep, value = line.partition(":")
        tags.append((no, name.strip() if sep else line.strip(), value.strip() if sep else None))
    return tags


def is_gps(name: str) -> bool:
    return name.replace(" ", "").lower().startswith("gps")


def problems(tags):
    out = []
    for no, name, value in tags:
        if value is None:
            out.append((no, name, "not a 'Name: value' line"))
        elif is_gps(name):
            out.append((no, name, "GPS tag would leak location; strip it before sharing"))
    return out


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def run(args: list[str]) -> int:
    if len(args) != 1:
        print("usage: desem FILE", file=sys.stderr)
        return 2
    try:
        tags = parse_tags(read_text(args[0]))
    except (OSError, UnicodeDecodeError) as exc:
        print(f"desem: cannot read {args[0]}: {exc}", file=sys.stderr)
        return 2
    found = problems(tags)
    for no, name, msg in found:
        print(f"{args[0]}:{no}: {name}: {msg}")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
