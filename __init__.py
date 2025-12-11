from .firefly_node import AdobeFireflyTextToImage

NODE_CLASS_MAPPINGS = {
    "AdobeFireflyTextToImage": AdobeFireflyTextToImage
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AdobeFireflyTextToImage": "Adobe Firefly (Text to Image)"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']