import geopandas as gpd
from pathlib import Path
from enriched_metadata.DataLoader import DataLoader
from enriched_metadata.MetadataExtraction import MetadataExtraction
from pandas import DataFrame
from geopandas import GeoDataFrame

class GeoMetadata(MetadataExtraction):

    def __init__(self, data: DataFrame | GeoDataFrame, config: dict = None, mapping: str | Path = None) -> None:
        super().__init__(data, config)
        # map named identifiers to boundaries
        if mapping is not None:
            self.identifier_to_geometry = gpd.read_file(mapping)
        else:
            self.identifier_to_geometry = None

    def extract(self):
        """Derive geo-spatial metadata:
        - spread: outer bounds
        """
        self.__extract_spread()

    def __extract_spread(self):
        """Determine outer bounds of geo-spatial variable."""
        if self.identifier_to_geometry is not None:
            # determine mapping column
            mapping_column_name = set(self.identifier_to_geometry.columns).intersection(set(self.data))
            if len(mapping_column_name) != 1:
                raise ValueError("Mapping file must contain exactly one matching column for source data.")
            mapping_column_name = list(mapping_column_name)[0]
            self.identifier_to_geometry["covered"] = self.identifier_to_geometry[f"{mapping_column_name}"].isin(self.data[f"{mapping_column_name}"])
            # keep only covered and unique geometries
            coverage_unique = self.identifier_to_geometry[self.identifier_to_geometry.covered].geometry.unique()
        else:
            coverage_unique = self.data.geometry.unique()
        self.metadata["spread"] = coverage_unique.union_all()