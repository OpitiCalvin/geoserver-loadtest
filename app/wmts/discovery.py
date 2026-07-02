from app.wmts.client import fetch_capabilities
from app.wmts.parser import parse_capabilities

def discover(host, verify_ssl=True, timeout=30):
    xml = fetch_capabilities(host, verify_ssl, timeout)
    return parse_capabilities(xml)