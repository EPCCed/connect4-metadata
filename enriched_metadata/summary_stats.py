"""
Something here?
"""

from dataclasses import dataclass
from pathlib import Path

from pandas import (
    DataFrame, StringDtype, Timedelta, concat, Series
)

from numpy import (
    nan, number, nanmax, nanmin, datetime64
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
            
        self.data_types = self.data.dtypes
        self.__extract_numerical_stats()
        self.__extract_object_stats()
        self.__extract_time_stats()

    @staticmethod
    def _sanitise_quartiles(col: Series, **kwargs:StatsConstants):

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
        
    @staticmethod
    def _object_sdc(stats: DataFrame):

        # SDC: we must not disclose the value of 'top' (this is data)
        stats = stats.loc[["count", "unique", "freq"]]

        # For any of these metrics (freq (of the top value), unique, or count), if the value is =<10, we should say it's not available, so set to NaN
        # (so we don't need the more complicated version of checking if count is =<10)
        stats.where(stats>10, nan, inplace=True) # `where` updates conditionals that _don't_ match

    def _nanrange(self) -> DataFrame:
        # np.ptp doesn't have a nanptp equivalent, so need to create our own
        mmax = nanmax(self.numerical_data, axis=0)
        mmin = nanmin(self.numerical_data, axis=0)
        return DataFrame({"range": mmax-mmin}, index=self.numerical_data.columns).T

    def _most_significant_timedelta(self, time_diff: Timedelta):
        
        units = ['Y', 'W', 'D', 'h', 'm']

        # Convert to each of the desired units
        formatted_deltas = [time_diff.to_timedelta64().astype(f'timedelta64[{unit}]') for unit in units]

        # we need to return it as a list of strings so that Pandas doesn't coerce it into its own timedelta
        # (if it was a NumPy timedelta it would try to do this when we concat to the dataframe!) - 
        # and this would lose the Year or Week attribute if this was the one returned

        # Have to treat Y differently, otherwise we get a TypeError:
        # TypeError: Cannot get a common metadata divisor for Numpy datetime metadata [W] and [Y] because they have incompatible nonlinear base time units.

        if formatted_deltas[0] > 0:
            # we know it's on order of years if the first element is positive
            self.time_deltas.append(str(formatted_deltas[0]))
        else:
            # get first element after eliminating the 0 values
            try:
                smallest_positive = [d for d in formatted_deltas if d > 0][0]
                self.time_deltas.append(str(smallest_positive))
            except IndexError:
                # all times were the same (let's say "approximately" for SDC to avoid giving info that all times are the same incase this infers info)
                self.time_deltas.append("All timestamps are approximately the same")

    def __extract_numerical_stats(self):
        """Return the summary statistics for numerical columns."""

        # only want numerical data
        self.numerical_data = self.data.select_dtypes(number)

        try:
            stats = self.numerical_data.describe()
        except ValueError:
            # No suitable column types
            return None

        ranges = self._nanrange()
        stats = concat([stats, ranges])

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
        self.data = self.data.select_dtypes("O")
            
        try:
            stats = self.data.describe(include=["O", StringDtype()])
        except ValueError:
            # No suitable column types
            return None

        stats = self._object_sdc(stats)
        self.metadata = self.metadata | stats.to_dict()

    def __extract_time_stats(self):
        """Return the summary statistics for time columns."""

        # if len(self.data_types) == 1 and self.data_types.apply(issubdtype, args=(object, number)).any():
        #     return None

        self.data = self.data.select_dtypes(datetime64)

        try:
            stats = self.data.astype('object').describe()
        except ValueError:
            # No suitable column types
            return None
    
        stats = self._object_sdc(stats)

        time_diffs = self.data.max() - self.data.min()

        # list to store the corrected, formatted timedeltas
        self.time_deltas = []
        time_diffs.apply(self._most_significant_timedelta)
        df_significant_timedeltas = DataFrame({"time range": self.time_deltas}, index=self.numerical_data.columns).T

        # note: purposefully no redaction of timedeltas for small number of variables:
        # rationale: it's not exact, and there's no amount of extra disclosiveness between a difference between the max and min of 
        # 2 items of data or 2000 items of data

        stats = concat([stats, df_significant_timedeltas])

        self.metadata = self.metadata | stats.to_dict()

    def visualise(self, outdir: str | Path = "./"):
        """Not implemented for this class."""
        super().visualise(outdir)
