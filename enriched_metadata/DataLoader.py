import pandas as pd
import geopandas as gpd
from pathlib import Path

class DataLoader():
    """Class for loading data into pandas from various sources.

    Attributes:
        allowed_formats (list): list of data formats that will be loaded from

    Methods:
        load(source)

    Private methods:
        __read_from_file(path)
    """
    def __init__(self, allowed_formats: list = None) -> None:
        """Instantiate a DataLoader.

        Args:
            allowed_formats (list, optional): List of data formats that the DataLoader should process. Defaults to None, in which case all implemented formats are processed.
        """
        if allowed_formats is not None:
            self.allowed_formats = allowed_formats
        else:
            self.allowed_formats = ["CSV", "GeoJSON"]

    def load(self, source: str | Path) -> pd.DataFrame  | gpd.GeoDataFrame:
        """Load data from source

        Args:
            source (str | Path): data source

        Raises:
            ValueError: unsupported data formats

        Returns:
            pd.DataFrame | gpd.GeoDataFrame: source data loaded into appropriate data frame
        """
        if isinstance(source, (str, Path)):
            # check if it's a filepath
            sourcepath = Path(source)
            if sourcepath.is_file():
                return self.__read_from_file(sourcepath.resolve())
        raise ValueError(f"This extraction mechanism currently only supports {self.allowed_formats}.")

    def __read_from_file(self, path: Path) -> pd.DataFrame | gpd.GeoDataFrame:
        if path.suffix == ".csv" and "CSV" in self.allowed_formats:
            return pd.read_csv(path)
        elif path.suffix == ".geojson" and "GeoJSON" in self.allowed_formats:
            return gpd.read_file(path)
        raise ValueError(f"This extraction mechanism currently only supports {self.allowed_formats}.")