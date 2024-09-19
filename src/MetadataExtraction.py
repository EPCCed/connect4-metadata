from abc import ABC, abstractmethod

class MetadataExtraction(ABC):
    """Class that all metadata extraction techniques should inherit from.
    """
    def __init__(self) -> None:
        pass

    def load_data(self):
        """Load data from variety of formats into a dataframe."""
        pass

    @abstractmethod
    def extract(self):
        """Should be overloaded with extraction technique."""
        raise NotImplementedError()

    @abstractmethod
    def visualise(self):
        """Optional, overload to produce visualisations of the extracted metadata."""
        raise NotImplementedError()