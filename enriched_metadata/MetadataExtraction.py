from abc import ABC, abstractmethod
from enriched_metadata.DataLoader import DataLoader
from pathlib import Path
from yaml import safe_load

class MetadataExtraction(ABC):
    """Base class that all metadata extraction techniques should inherit from.

    Attributes:
        data (pd.DataFrame): source data that the metadata should be extracted from.
        metadata (Dict): output of extraction

    Methods:
        extract()
        visualise()
    """
    def __init__(self, data_loader: DataLoader, source: str | Path, specification: str | Path = None) -> None:
        """Loads data.

        Args:
            data_loader (DataLoader): DataLoader object to use for loading source data.
            source (str | Path): data source, e.g. filepath
            specification (str | Path, optional): path to specification file. Defaults to None.
        """
        self.data = data_loader.load(source)
        if specification is not None:
            with open(specification, "r") as sf:
                config = safe_load(sf)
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

    def visualise(self):
        """Optional, overload to produce visualisations of the extracted metadata."""
        raise NotImplementedError()