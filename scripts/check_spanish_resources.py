#!/usr/bin/env python3
"""Check that every translatable default Android string has a reviewed Spanish value."""
from collections import Counter
from pathlib import Path
import re
import xml.etree.ElementTree as ET

RES = Path(__file__).resolve().parents[1] / "app" / "src" / "main" / "res"
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[a-zA-Z]")
MARKUP = re.compile(r"</?[a-zA-Z0-9]+>")

def entries(path):
    children = list(ET.parse(path).getroot())
    result = {(item.tag, item.attrib["name"]): item for item in children}
    assert len(result) == len(children), f"Duplicate resource in {path}"
    return result

def signature(value):
    return Counter(PLACEHOLDER.findall(value)), Counter(MARKUP.findall(value))

source = entries(RES / "values" / "strings.xml")
es = entries(RES / "values-es" / "strings.xml")
required = {key for key, entry in source.items() if entry.get("translatable") != "false"}
assert set(es) == required, f"Missing: {required - set(es)}, extra: {set(es) - required}"

for key in sorted(required):
    original, translation = source[key], es[key]
    if original.tag == "plurals":
        src_items = {item.attrib["quantity"]: item for item in original}
        es_items = {item.attrib["quantity"]: item for item in translation}
        # CLDR Spanish cardinal rules also use 'many'; English's default 'other'
        # is the corresponding semantic fallback and carries identical formatting.
        assert set(es_items) == set(src_items) | {"many"}, f"Plural categories differ: {key}"
        for quantity, translated in es_items.items():
            reference = src_items[quantity] if quantity in src_items else src_items["other"]
            assert signature("".join(reference.itertext())) == signature("".join(translated.itertext())), f"Invalid plural placeholders: {key}/{quantity}"
    else:
        text = "".join(translation.itertext())
        assert text.strip(), f"Empty Spanish resource: {key}"
        assert signature("".join(original.itertext())) == signature(text), f"Invalid placeholders or markup: {key}"

print(f"Verified {len(required)} translatable resources, including plurals, with matching placeholders and markup.")
