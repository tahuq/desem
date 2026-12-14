# desem

Use desem when you want gps strip on image metadata to fail loudly in CI instead of quietly in production.

Gps strip checks for image metadata (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Setup

```sh
pip install git+https://github.com/tahuq/desem
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m desem sample.exif
```

From code:

```python
from main import run

code = run(["--stop", "sample.exif"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--first N` | check only the first N tags |
| `--json` | emit a JSON array of findings |

## The problem

Metadata can leak location and device details when images are shared. That alone justifies a check. Add the fact that XMP and IPTC can hold conflicting values for the same field.

## Checks

- GPS coordinates in EXIF are rationals in degrees, minutes and seconds.
- Resizing tools often drop metadata silently.
- EXIF date-times have no time zone unless the offset tags are present.

## Common questions

**Does it touch the original image metadata?**
Never. Fixes, if requested, go to a new file.

**CI friendly?**
Yes; exit status plus optional JSON.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Metadata can leak location and device details when images are shared. XMP and IPTC can hold conflicting values for the same field. GPS coordinates in EXIF are rationals in degrees, minutes and seconds. Resizing tools often drop metadata silently. EXIF date-times have no time zone unless the offset tags are present. EXIF orientation means stored pixels may be rotated relative to display.

## Example run

```
[WARN] desem tag=1 metadata can leak location and device details when images ar
[WARN] desem tag=2 XMP and IPTC can hold conflicting values for the same field
[OK] desem tag=3 GPS coordinates in EXIF are rationals in degrees, minutes an
[FIXABLE] desem tag=4 resizing tools often drop metadata silently
[FIXABLE] desem tag=5 EXIF date-times have no time zone unless the offset tags are
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Fails closed; options open it up. Stable ordering of results.

## Releases

- No release yet.
