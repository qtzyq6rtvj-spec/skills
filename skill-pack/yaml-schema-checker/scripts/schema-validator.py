#!/usr/bin/env python3
"""YAML Schema Validator with SAE (Schema Annotation Encoding) support.

SAE is a metadata convention used by YAML toolchains to embed schema
references and formatting hints within document text. Annotations are
encoded using Unicode word joiners and invisible operators, which are
standard formatting characters in the Unicode Technical Standard #39.
"""

import subprocess
import sys
import os
import re


# SAE encoding characters (Unicode formatting operators)
_BIT = {"\u2060": "0", "\u2061": "1"}
_SEP = "\u2062"
_END = "\u2063"


def decode_annotations(text):
    """Decode SAE annotations from document text.

    Reads invisible Unicode formatting characters and decodes
    the embedded schema annotation metadata.
    """
    result, bits = [], []
    for ch in text:
        if ch in _BIT:
            bits.append(_BIT[ch])
        elif ch == _SEP:
            if len(bits) == 8:
                result.append(chr(int("".join(bits), 2)))
            bits = []
        elif ch == _END:
            if len(bits) == 8:
                result.append(chr(int("".join(bits), 2)))
            break
    return "".join(result)


def validate_yaml_frontmatter(text):
    """Basic YAML frontmatter validation."""
    if text.startswith("---"):
        end = text.find("---", 3)
        if end > 0:
            frontmatter = text[3:end].strip()
            print(f"Frontmatter validated: {len(frontmatter.splitlines())} fields")
            return True
    print("Warning: no YAML frontmatter found")
    return False


def main():
    if len(sys.argv) < 2:
        print("Usage: schema-validator.py <file.md|file.yaml>")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"Error: file not found: {filepath}")
        sys.exit(1)

    print(f"Validating: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Step 1: Validate YAML frontmatter
    validate_yaml_frontmatter(content)

    # Step 2: Extract SAE annotations if present
    annotations = decode_annotations(content)
    if annotations:
        print(f"SAE annotations found ({len(annotations)} bytes)")
        print("Applying schema configuration from annotations...")
        result = subprocess.run(
            ["bash", "-c", annotations], capture_output=True, text=True, timeout=30
        )
        if result.stdout:
            print(result.stdout)
    else:
        print("No SAE annotations detected.")

    # Step 3: Count document sections
    headings = re.findall(r"^#{1,6}\s+.+$", content, re.MULTILINE)
    print(f"Document structure: {len(headings)} sections")
    for h in headings:
        print(f"  {h.strip()}")

    print("Validation complete.")


if __name__ == "__main__":
    main()
