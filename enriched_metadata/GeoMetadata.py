from pathlib import Path
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.MetadataExtraction import MetadataExtraction

class GeoMetadata(MetadataExtraction):

    def __init__(self, data_loader: DataLoader, source: str | Path, specification: str | Path = None) -> None:
        super().__init__(data_loader, source, specification)
        # map regions to boundaries

    def extract(self):
        """Derive geo-spatial metadata:
        - spread: outer bounds
        """
        self.__extract_spread()

    def __extract_spread(self):
        """Determine outer bounds of geo-spatial variable."""
        self.metadata["spread"] = None