import json
import re
from html.parser import HTMLParser
from pathlib import Path

_lookup_path = Path(__file__).parent / "pulse_lookup.json"
with open(_lookup_path) as f:
    _lookup = json.load(f)

_tag_map = {e["tag"]: format(e["token"], "04X") for e in _lookup["tags"]}
_class_map = {e["class"]: format(e["token"], "04X") for e in _lookup["classes"]}
_reverse_map = {v: k for k, v in _tag_map.items()} | {v: k for k, v in _class_map.items()}

_VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "param", "source", "track", "wbr",
}


class _Node:
    def __init__(self, tag: str, attrs: list):
        self.tag = tag
        self.classes: list[str] = []
        self.children: list["_Node | str"] = []
        for name, value in attrs:
            if name in ("class", "classname") and value:
                self.classes = value.split()


class _PulseParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self._root = _Node("__root__", [])
        self._stack: list[_Node] = [self._root]

    def handle_starttag(self, tag, attrs):
        node = _Node(tag, attrs)
        self._stack[-1].children.append(node)
        if tag not in _VOID_ELEMENTS:
            self._stack.append(node)

    def handle_endtag(self, tag):
        if tag not in _VOID_ELEMENTS and len(self._stack) > 1:
            self._stack.pop()

    def handle_data(self, data):
        text = data.strip()
        if text:
            self._stack[-1].children.append(text)


def _encode_node(node: _Node) -> str:
    tag_hex = _tag_map.get(node.tag, f"~{node.tag}~")

    class_parts = [_class_map.get(cls, f"~{cls}~") for cls in node.classes]

    prefix = tag_hex
    if class_parts:
        prefix += ":" + ",".join(class_parts)

    if not node.children:
        return prefix

    elem_children = [c for c in node.children if isinstance(c, _Node)]

    if not elem_children:
        return prefix + "|" + " ".join(c for c in node.children if isinstance(c, str))

    parts = []
    for child in node.children:
        if isinstance(child, str):
            parts.append("|" + child)
        else:
            parts.append(_encode_node(child))

    return prefix + "[" + ";".join(parts) + "]"


def to_string_form(pulse: str) -> str:
    return re.sub(r'[0-9A-F]{4}', lambda m: _reverse_map.get(m.group(0), m.group(0)), pulse)


def encode(code: str) -> str:
    parser = _PulseParser()
    parser.feed(code)

    parts = []
    for child in parser._root.children:
        if isinstance(child, _Node):
            parts.append(_encode_node(child))
        elif isinstance(child, str):
            parts.append(child)

    return ";".join(parts)
