"""
Something here?
"""

from dataclasses import dataclass
from pathlib import Path
import pandas as pd
from pandas import (
    DataFrame, StringDtype
)
from numpy import (
    dtype, nan, int64, float64, number, nanmax, nanmin
)
from enriched_metadata.MetadataExtraction import MetadataExtraction

@dataclass
class StatsConstants:
    safe_count: int
    summary_stat_name: (str | list )

MEDIAN = StatsConstants(20, "50%")
QUARTILES = StatsConstants(40, ["25%","75%"])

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

    @staticmethod
    def _sanitise_quartiles(col, **kwargs:StatsConstants):

        """
        Set NaN to quartile and median values where the count is under a threshold:
            - median should be NaN if the count is <20
            - 25/75% quartiles should be NaN if the count is <40 
        """

        sdc_count = kwargs["sdc_count"]
        safe_count = sdc_count.safe_count
        row = sdc_count.summary_stat_name

        if col["count"] < safe_count:
            col[row] = nan
        
    def nanrange(self):
        # np.ptp doesn't have a nanptp equivalent, so need to create our own
        mmax = nanmax(self.numerical_data, axis=0)
        mmin = nanmin(self.numerical_data, axis=0)
        return DataFrame({"range": mmax-mmin}, index=self.numerical_data.columns).T

    def __extract_numerical_stats(self):
        """Return the summary statistics for numerical columns."""

        # only want numerical data
        self.numerical_data = self.data.select_dtypes(number)

        stats = self.numerical_data.describe()

        ranges = self.nanrange()
        stats = pd.concat([stats, ranges])

        ##
        # all datasets that are smaller than 10 need to be NULLed for disclosure control

        # rationale: `where` is the only function which seems to apply numpy.nan; 
        # lambda x: x == numpy.nan if x['count'] =<10 else x created False values, not NaNs, 
        # so needed a .where clause that set numpy.nan to all rows (i.e. something that always returns False)
        ##
        
        stats = stats.apply(lambda x: x if x['count'] > 10 else x.where(x.index == None), axis=0)

        # quartiles have special requirements to be considered non-disclosive; 50 (i.e. median) requires a count of 20, 25 / 75 require a count of 40 
        # there's probably a cleaner way to do this... (I think it's too complicated to do as a lambda)
        stats.apply(self._sanitise_quartiles, sdc_count=MEDIAN)
        stats.apply(self._sanitise_quartiles, sdc_count=QUARTILES)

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
        # (so we don't need the more complicated version of checking if count is =<10)
        stats.where(stats>10, nan, inplace=True) # `where` updates conditionals that _don't_ match

        self.metadata = self.metadata | stats.to_dict()

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        super().visualise(outdir)
