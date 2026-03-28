import io

import xmltodict
from xmltodict import unparse


sample_xml = """<?xml version="1.0"?>
<root><item id="1">a</item></root>
"""
as_dict: dict = xmltodict.parse(sample_xml)


# --- dict to XML string ---
data = {"root": {"item": [{"@id": "1", "#text": "a"}, {"@id": "2", "#text": "b"}]}}
xml_out = unparse(data, pretty=True)


# --- round-trip ---
buf = io.StringIO(xml_out)
roundtrip = xmltodict.parse(buf.getvalue())
