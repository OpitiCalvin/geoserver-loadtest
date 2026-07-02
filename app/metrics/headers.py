def is_image_response(response):
    content_type = response.headers.get("Content-Type", "")
    return content_type.startswith("image/")
