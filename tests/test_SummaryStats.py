import pytest
from pandas import DataFrame
from numpy import isnan

from enriched_metadata.summary_stats import SummaryStats

@pytest.fixture
def small_summary_stats_instance(data_frame: DataFrame) -> SummaryStats:
    ss = SummaryStats(data_frame)
    ss.extract()
    return ss

@pytest.fixture
def large_summary_stats_instance(large_data_frame: DataFrame) -> SummaryStats:
    ss = SummaryStats(large_data_frame)
    ss.extract()
    return ss

def test_small_descriptive_stats(small_summary_stats_instance: SummaryStats):

    assert isnan(small_summary_stats_instance.metadata["scores"]["count"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["mean"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["std"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["min"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["25%"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["50%"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["75%"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["max"])
    assert isnan(small_summary_stats_instance.metadata["scores"]["range"])
    assert isnan(small_summary_stats_instance.metadata["dates"]["count"]) 
    assert "mean" not in small_summary_stats_instance.metadata["dates"]
    assert "std" not in small_summary_stats_instance.metadata["dates"]
    assert "max" not in small_summary_stats_instance.metadata["dates"]
    assert "range" not in small_summary_stats_instance.metadata["dates"]
    assert small_summary_stats_instance.metadata["dates"]["time_range"] == "1 years"
    assert "time_range" not in small_summary_stats_instance.metadata["not_enough_dates"] 
    assert small_summary_stats_instance.metadata["incomplete_dates"]["time_range"] == "All timestamps are approximately the same"

def test_large_descriptive_stats_objects(large_summary_stats_instance: SummaryStats):

    assert large_summary_stats_instance.metadata["name"]["count"] == 11
    assert large_summary_stats_instance.metadata["name"]["unique"] == 11
    assert isnan(large_summary_stats_instance.metadata["name"]["freq"])
    assert isnan(large_summary_stats_instance.metadata["region"]["unique"])
    assert large_summary_stats_instance.metadata["region"]["freq"] == 11
    assert large_summary_stats_instance.metadata["dates"]["count"] == 11
    assert isnan(large_summary_stats_instance.metadata["dates"]["freq"])
    assert large_summary_stats_instance.metadata["dates"]["time_range"] == "7 weeks"
    
def test_large_descriptive_stats_numbers(large_summary_stats_instance: SummaryStats):
    
    assert large_summary_stats_instance.metadata["scores"]["count"] == 11
    assert large_summary_stats_instance.metadata["scores"]["std"] == 3
    assert large_summary_stats_instance.metadata["scores"]["mean"] == 3
    assert large_summary_stats_instance.metadata["scores"]["min"] == 1
    assert isnan(large_summary_stats_instance.metadata["scores"]["25%"])
    assert isnan(large_summary_stats_instance.metadata["scores"]["50%"])
    assert isnan(large_summary_stats_instance.metadata["scores"]["75%"])
    assert large_summary_stats_instance.metadata["scores"]["max"] == 9
    assert large_summary_stats_instance.metadata["scores"]["range"] == 8