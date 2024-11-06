import geopandas as gpd
from pathlib import Path
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.MetadataExtraction import MetadataExtraction
from pandas import DataFrame
from geopandas import GeoDataFrame

class GeoMetadata(MetadataExtraction):

    def __init__(self, data: DataFrame | GeoDataFrame, specification: str | Path = None, mapping: str | Path = None) -> None:
        super().__init__(data, specification)
        # map regions to boundaries
        if mapping is not None:
            self.region_to_boundary = gpd.read_file(mapping)
        else:
            self.region_to_boundary = None

    def extract(self):
        """Derive geo-spatial metadata:
        - spread: outer bounds
        """
        self.__extract_spread()

    def __extract_spread(self):
        """Determine outer bounds of geo-spatial variable."""
        if self.region_to_boundary is not None:
            covered_area = None  # TODO
        self.metadata["spread"] = None