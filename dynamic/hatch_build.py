from hatchling.metadata.plugin.interface import MetadataHookInterface


class DynamicRequiresPythonMetadataHook(MetadataHookInterface):
    def update(self, metadata: dict) -> None:
        metadata["requires-python"] = ">=3.12,<3.13"
