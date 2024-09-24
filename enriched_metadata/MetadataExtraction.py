from abc import ABC, abstractmethod
from DataLoader import DataLoader
from pathlib import Path

class MetadataExtraction(ABC):
    """Base class that all metadata extraction techniques should inherit from.

    Attributes:
        data (pd.DataFrame): source data that the metadata should be extracted from.

    Methods:
        extract()
        visualise()
    """
    def __init__(self, dl: DataLoader, source: str | Path) -> None:
        """Loads data.

        Args:
            dl (DataLoader): DataLoader object to use for loading source data.
            source (str | Path): data source, e.g. filepath
        """
        self.data = dl.load(source)

    @abstractmethod
    def extract(self):
        """Should be overloaded with extraction technique."""
        raise NotImplementedError()

    @abstractmethod
    def visualise(self):
        """Optional, overload to produce visualisations of the extracted metadata."""
        raise NotImplementedError()