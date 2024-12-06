from abc import ABC, abstractmethod
from pandas import DataFrame
from geopandas import GeoDataFrame
from pathlib import Path

class MetadataExtraction(ABC):
    """Base class that all metadata extraction techniques should inherit from.

    Attributes:
        data (pd.DataFrame): source data that the metadata should be extracted from.
        metadata (Dict): output of extraction

    Methods:
        extract()
        visualise()
    """
    def __init__(self, data: DataFrame | GeoDataFrame, config: dict = None) -> None:
        """Loads data.

        Args:
            data (pd.DataFrame | gpd.GeoDataFrame): source data loaded into appropriate data frame
            config (dict, optional): configuration of variables.
        """
        self.data = data
        if config is not None:
            # drop all but the specified variables
            self.data = self.data.loc[:, config["variables"]]
            # check for any specifications for this particular metadata extraction class
            if config.get("metadata") is not None:
                extraction_class_name = type(self).__name__
                if config["metadata"].get(extraction_class_name) is not None:
                    self.data = self.data.loc[:, config["metadata"][extraction_class_name]["variables"]]
        self.metadata = {}

    @abstractmethod
    def extract(self):
        """Should be overloaded with extraction technique."""
        raise NotImplementedError()

    @abstractmethod
    def visualise(self, outdir: str | Path = "./"):
        """Optional, overload to produce visualisations of the extracted metadata.

        Args:
            outdir (str | Path, optional): Directory to store visualisation outputs in. Defaults to "./".
        """
        raise NotImplementedError()