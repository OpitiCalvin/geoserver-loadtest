def validate_layers(config, capabilities):
    available = {layer.identifier for layer in capabilities.layers}

    for layer in config.layers:
        if layer.name not in available:
            raise RuntimeError(
            f"Configured layer not found: {layer.name}")