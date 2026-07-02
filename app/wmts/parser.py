import xml.etree.ElementTree as ET

from app.wmts.models import Capabilities, Layer, TileMatrix, TileMatrixSet

NS = {
    "wmts": "http://www.opengis.net/wmts/1.0",
    "ows": "http://www.opengis.net/ows/1.1",
}


def parse_capabilities(xml_text: str) -> Capabilities:
    root = ET.fromstring(xml_text)

    layers = []
    matrix_sets = []

    contents = root.find("wmts:Contents", NS)
    if contents is None:
        raise RuntimeError("WMTS Contents missing")

    # parse layers
    for layer in contents.findall("wmts:Layer", NS):
        identifier = layer.find("ows:Identifier", NS).text
        title_el = layer.find("ows:Title", NS)

        title = title_el.text if title_el is not None else identifier

        formats = [fmt.text for fmt in layer.findall("wmts:Format", NS)]

        styles = []
        for style in layer.findall("wmts:Style", NS):
            style_id = style.find("ows:Identifier", NS)
            if style_id is not None:
                styles.append(style_id.text)

        matrix_links = []
        for link in layer.findall("wmts:TileMatrixSetLink", NS):
            matrix = link.find("wmts:TileMatrixSet", NS)
            if matrix is not None:
                matrix_links.append(matrix.text)

        layers.append(
            Layer(
                identifier=identifier,
                title=title,
                formats=formats,
                styles=styles,
                matrix_set_links=matrix_links,
            )
        )

    # parse matrix sets
    for tms in contents.findall("wmts:TileMatrixSet", NS):
        identifier = tms.find("ows:Identifier", NS).text
        crs = tms.find("ows:SupportedCRS", NS).text

        matrices = []

        for matrix in tms.findall("wmts:TileMatrix", NS):
            matrix_id = matrix.find("ows:Identifier", NS).text
            scale = float(matrix.find("wmts:ScaleDenominator", NS).text)

            top_left = matrix.find("wmts:TopLeftCorner", NS).text
            x, y = map(float, top_left.split())

            tile_width = int(matrix.find("wmts:TileWidth", NS).text)
            tile_height = int(matrix.find("wmts:TileHeight", NS).text)

            matrix_width = int(matrix.find("wmts:MatrixWidth", NS).text)
            matrix_height = int(matrix.find("wmts:MatrixHeight", NS).text)

            matrices.append(
                TileMatrix(
                    identifier=matrix_id,
                    scale_denominator=scale,
                    top_left_corner=(x, y),
                    tile_width=tile_width,
                    tile_height=tile_height,
                    matrix_width=matrix_width,
                    matrix_height=matrix_height,
                )
            )

        matrix_sets.append(
            TileMatrixSet(identifier=identifier, supported_crs=crs, matrices=matrices)
        )

    return Capabilities(layers=layers, matrix_sets=matrix_sets)
