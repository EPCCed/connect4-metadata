"""
Something here?
"""

from pathlib import Path
from pandas import (
    DataFrame, StringDtype
)
from numpy import (
    dtype, nan, int64, float64, number
)
from enriched_metadata.MetadataExtraction import MetadataExtraction

class SummaryStats(MetadataExtraction):

    """
        SummaryStats module
    """

    # constrain to DataFrame only - doesn't make sense for GeoDataFrame
    def __init__(self, data: DataFrame, config: dict = None) -> None:
        super().__init__(data, config)

    def extract(self) -> dict:
        """
        Derive summary statistics:
        - count: Number of none-empty values
        - mean: arithmetic mean of non-missing data
        - std: standard deviation of non-missing data
        - min: minumum value of the data
        - 25%: 25th percentile of the data
        - 50%: 50th percentile (i.e. median) of the data
        - 75%: 75th percentile of the data
        - max: maximum value of the data
        """
        if not isinstance(self.data, DataFrame):
            raise AttributeError("The data needs to be a Pandas DataFrame")
            
        self.data_types = self.data.dtypes.to_list()
        self.__extract_numerical_stats()
        self.__extract_object_stats()

    def __extract_numerical_stats(self):
        """Return the summary statistics for numerical columns."""

        if (dtype('int64') or dtype('float64')) in self.data_types:
            stats = self.data.describe(include=number)

            # For count, if the value is =<10, we should say it's not available, so set to NaN
            counts = stats.loc["count"]
            stats.loc["count"] = counts.where(counts>10, nan)

            # the `|` operator concatenates two dicts
            self.metadata = self.metadata | stats.to_dict()

    def __extract_object_stats(self):
        """Return the summary statistics for non-numeric columns."""

        # let's check all other column types: if only 1 dtype and it's a number, we can ignore it (positive booleans are easier to comprehend!)

        if len(self.data_types) == 1 and (dtype("int64") or dtype("float64")) in self.data_types:
            return None
            
        stats = self.data.describe(include=["O", StringDtype()])

        # SDC: we must not disclose the value of 'top' (this is data)
        stats = stats.loc[["count", "unique", "freq"]]

        # For any of these metrics (freq (of the top value), unique, or count), if the value is =<10, we should say it's not available, so set to NaN
        stats.where(stats>10, nan, inplace=True) # `where` updates conditionals that _don't_ match

        self.metadata = self.metadata | stats.to_dict()

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        return None
        # super().visualise(outdir)
