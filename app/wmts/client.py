import requests


def fetch_capabilities(host: str, verify_ssl=True, timeout=30):
    url = f"{host}/geoserver/gwc/service/wmts?SERVICE=WMTS&REQUEST=GetCapabilities"

    response = requests.get(url, timeout=timeout, verify=verify_ssl)
    response.raise_for_status()
    return response.text
