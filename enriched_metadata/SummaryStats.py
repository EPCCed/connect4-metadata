from pathlib import Path
from enriched_metadata.MetadataExtraction import MetadataExtraction

class SummaryStats(MetadataExtraction):
    def extract(self):
        """Derive summary statistics:
        - count: Number of none-empty values
        - mean: arithmetic mean of non-missing data
        - std: standard deviation of non-missing data
        - min: minumum value of the data
        - 25%: 25th percentile of the data
        - 50%: 50th percentile (i.e. median) of the data
        - 75%: 75th percentile of the data
        - max: maximum value of the data
        """
        self.__extract_stats()

    def __extract_stats(self):
        """Return the summary statistics."""

        try:
            stats = self.data.describe()
        except:
            # or is this better just as a print statement?
            raise ValueError("Data needs to be a Pandas DataFrame")
        else:
            # | concatenates two dicts
            self.metadata = self.metadata | stats[0].to_dict()

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        return super().visualise(outdir)