"""Module for converting dictionary to XML."""
from xml.etree.ElementTree import Element, SubElement, tostring

def to_xml(variables: dict) -> str:
    """Converts evaluated variables into an XML string."""
    root = Element("config")
    for key, value in variables.items():
        _build_xml_node(root, key, value)
    return tostring(root, encoding="unicode")

def _build_xml_node(parent: Element, key: str, value) -> None:
    """Recursively builds XML elements."""
    elem = SubElement(parent, key)
    if isinstance(value, dict):
        for sub_key, sub_val in value.items():
            _build_xml_node(elem, sub_key, sub_val)
    elif isinstance(value, list):
        for item in value:
            _build_xml_node(elem, "item", item)
    else:
        elem.text = str(value)