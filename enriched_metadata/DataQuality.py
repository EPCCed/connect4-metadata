from pathlib import Path
from enriched_metadata.MetadataExtraction import MetadataExtraction

class DataQuality(MetadataExtraction):
    def extract(self):
        """Derive data quality indicators:
        - missing: Number of missing entries
        - completeness: Percentage of non-missing data
        """
        self.__extract_missing()

    def __extract_missing(self):
        """Count the number of missing entries in each variable and divide by length for completeness."""
        missing = self.data.isnull().sum()
        self.metadata["missing"] = missing.to_dict()
        completeness = self.data.count() / len(self.data) * 100
        self.metadata["completeness"] = completeness.to_dict()

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        return super().visualise(outdir)