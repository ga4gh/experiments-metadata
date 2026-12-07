#!/usr/bin/env python3
"""Convert a LinkML YAML schema to a JSON-LD document.

Install: python -m pip install linkml
Usage: python linkml_yaml_to_jsonld.py experiment_metadata_core.yaml
"""

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("schema", type=Path, help="Input LinkML YAML schema")
    parser.add_argument(
        "-o", "--output", type=Path,
        help="Output file (defaults to the input path with a .jsonld suffix)",
    )
    args = parser.parse_args()

    if not args.schema.is_file():
        parser.error(f"Schema file does not exist: {args.schema}")

    output = args.output if args.output else args.schema.with_suffix(".jsonld")
    if output.resolve() == args.schema.resolve() or (
        output.exists() and output.samefile(args.schema)
    ):
        parser.error("Choose an output file different from the input schema.")

    try:
        from linkml.generators.jsonldgen import JSONLDGenerator
    except ModuleNotFoundError as exc:
        if exc.name == "linkml":
            parser.exit(1, "LinkML is required. Install it with: python -m pip install linkml\n")
        raise

    try:
        document = JSONLDGenerator(str(args.schema), format="jsonld").serialize()
    except Exception as exc:
        parser.exit(1, f"Could not convert {args.schema}: {exc}\n")

    try:
        output.write_text(document, encoding="utf-8")
    except OSError as exc:
        parser.exit(1, f"Could not write {output}: {exc}\n")

    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
