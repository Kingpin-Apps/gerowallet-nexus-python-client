#!/usr/bin/env python3
"""Adapt openapi.json for openapi-python-client, without changing openapi.json itself.

    python3 scripts/python-spec.py openapi.json build/openapi-python.json

openapi.json is the same document swift-nexus-api bundles. Two parts of it trip
openapi-python-client 0.30.

1. Nexus answers ``null`` for many optional fields the document declares
   non-nullable (``nonce_vrf`` on a block, ``inlineDatum`` and
   ``referenceScript`` on a UTxO). Swift's decoder reads ``null`` as absent, but
   the generated Python calls ``from_dict(None)`` and fails. Every optional
   property of every schema is made nullable, so ``null`` reads as ``None``.

2. ``POST /api/transactions/submit`` takes the
transaction either as a JSON hex string or as raw CBOR, and declares both as
``type: string``. The generator then cannot tell the two bodies apart and
calls ``.payload`` on a ``str``. Declaring the CBOR body ``format: binary``
makes it a ``File``, so the generated call sends a hex ``str`` as JSON and a
``File`` as ``application/cbor``.

Python 3 stdlib only. Running it again on the same input gives the same output.
"""

import json
import sys
from pathlib import Path


def _nullable(schema: dict) -> dict:
    """The same property schema, also accepting ``null``."""
    if "$ref" in schema or "allOf" in schema:
        extra = {k: v for k, v in schema.items() if k in ("description", "example", "examples", "title", "deprecated")}
        inner = {k: v for k, v in schema.items() if k not in extra}
        return {"anyOf": [inner, {"type": "null"}], **extra}
    for key in ("anyOf", "oneOf"):
        if key in schema:
            if not any(option.get("type") == "null" for option in schema[key]):
                schema[key] = [*schema[key], {"type": "null"}]
            return schema
    kind = schema.get("type")
    if isinstance(kind, str) and kind != "null":
        schema["type"] = [kind, "null"]
    elif isinstance(kind, list) and "null" not in kind:
        schema["type"] = [*kind, "null"]
    return schema


def make_optional_properties_nullable(doc: dict) -> int:
    """Let every property outside its schema's ``required`` list be ``null``."""
    changed = 0

    def visit(schema: object) -> None:
        nonlocal changed
        if isinstance(schema, list):
            for item in schema:
                visit(item)
            return
        if not isinstance(schema, dict):
            return
        required = set(schema.get("required", []))
        properties = schema.get("properties")
        if isinstance(properties, dict):
            for name, prop in list(properties.items()):
                if isinstance(prop, dict) and name not in required:
                    properties[name] = _nullable(prop)
                    changed += 1
        for key, value in schema.items():
            if key != "properties":
                visit(value)
        if isinstance(properties, dict):
            for prop in properties.values():
                visit(prop)

    visit(doc.get("components", {}).get("schemas", {}))
    return changed


def main() -> None:
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    doc = json.loads(source.read_text())
    changed = 0
    for item in doc["paths"].values():
        for operation in item.values():
            if not isinstance(operation, dict):
                continue
            content = operation.get("requestBody", {}).get("content", {})
            cbor = content.get("application/cbor")
            if cbor and cbor.get("schema", {}).get("format") == "byte":
                cbor["schema"] = {"type": "string", "format": "binary"}
                changed += 1
    nullable = make_optional_properties_nullable(doc)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(doc, indent=2) + "\n")
    print(f"{nullable} optional properties made nullable; {changed} CBOR request bodies made binary -> {target}")


if __name__ == "__main__":
    main()
