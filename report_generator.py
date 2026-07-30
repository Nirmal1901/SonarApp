"""
Generates account summary reports from XML feeds supplied by upstream
lender integrations.
"""
import xml.etree.ElementTree as ET


# BUG 11 (Sonar: S2755 - XML parsers should not be vulnerable to XXE
# attacks, CWE-611)
# xml.etree.ElementTree does not disable external entity resolution by
# default when parsing untrusted XML, allowing XXE attacks (file
# disclosure, SSRF) if `xml_data` comes from an external source.
def parse_lender_feed(xml_data):
    root = ET.fromstring(xml_data)
    records = []
    for record in root.findall("record"):
        records.append({
            "id": record.get("id"),
            "amount": record.findtext("amount"),
        })
    return records


def build_summary(records):
    total = 0
    # BUG 12 (Sonar: S1481 - Unused local variable)
    unused_flag = True
    for r in records:
        try:
            total += float(r["amount"])
        except (TypeError, ValueError):
            continue
    return {"count": len(records), "total": total}


def generate_report(xml_data):
    records = parse_lender_feed(xml_data)
    return build_summary(records)
