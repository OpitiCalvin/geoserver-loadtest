def build_wmts_url(layer, tile):
    return (
        "/geoserver/gwc/service/wmts?"
        "SERVICE=WMTS"
        "&REQUEST=GetTile"
        "&VERSION=1.0.0"
        f"&LAYER={layer.name}"
        "&STYLE="
        f"&FORMAT={layer.format}"
        f"&TILEMATRIXSET={layer.matrix_set}"
        f"&TILEMATRIX={tile.zoom}"
        f"&TILEROW={tile.row}"
        f"&TILECOL={tile.col}"
    )
