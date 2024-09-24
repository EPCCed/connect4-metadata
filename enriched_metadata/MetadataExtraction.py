from abc import ABC, abstractmethod
from enriched_metadata.DataLoader import DataLoader
from pathlib import Path

class MetadataExtraction(ABC):
    """Base class that all metadata extraction techniques should inherit from.

    Attributes:
        data (pd.DataFrame): source data that the metadata should be extracted from.

    Methods:
        extract()
        visualise()
    """
    def __init__(self, data_loader: DataLoader, source: str | Path) -> None:
        """Loads data.

        Args:
            data_loader (DataLoader): DataLoader object to use for loading source data.
            source (str | Path): data source, e.g. filepath
        """
        self.data = data_loader.load(source)

    @abstractmethod
    def extract(self):
        """Should be overloaded with extraction technique."""
        raise NotImplementedError()

    def visualise(self):
        """Optional, overload to produce visualisations of the extracted metadata."""
        raise NotImplementedError()