import pytest
import pandas as pd
import numpy as np

from enriched_metadata.summary_stats import SummaryStats

@pytest.fixture
def small_summary_stats_instance(data_frame: pd.DataFrame) -> SummaryStats:
    ss = SummaryStats(data_frame)
    ss.extract()
    return ss

@pytest.fixture
def large_summary_stats_instance(large_data_frame: pd.DataFrame) -> SummaryStats:
    ss = SummaryStats(large_data_frame)
    ss.extract()
    return ss

def test_small_descriptive_stats(small_summary_stats_instance: SummaryStats):

    assert np.isnan(small_summary_stats_instance.metadata["scores"]["count"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["mean"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["std"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["min"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["25%"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["50%"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["75%"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["max"])
    assert np.isnan(small_summary_stats_instance.metadata["scores"]["range"])

def test_large_descriptive_stats_objects(large_summary_stats_instance: SummaryStats):

    assert large_summary_stats_instance.metadata["name"]["count"] == 11
    assert large_summary_stats_instance.metadata["name"]["unique"] == 11
    assert np.isnan(large_summary_stats_instance.metadata["name"]["freq"])
    assert np.isnan(large_summary_stats_instance.metadata["region"]["unique"])
    assert large_summary_stats_instance.metadata["region"]["freq"] == 11
    
def test_large_descriptive_stats_numbers(large_summary_stats_instance: SummaryStats):
    
    assert large_summary_stats_instance.metadata["scores"]["count"] == 11
    assert large_summary_stats_instance.metadata["scores"]["std"] == 3
    assert large_summary_stats_instance.metadata["scores"]["mean"] == 3
    assert large_summary_stats_instance.metadata["scores"]["min"] == 1
    assert np.isnan(large_summary_stats_instance.metadata["scores"]["25%"])
    assert np.isnan(large_summary_stats_instance.metadata["scores"]["50%"])
    assert np.isnan(large_summary_stats_instance.metadata["scores"]["75%"])
    assert large_summary_stats_instance.metadata["scores"]["max"] == 9
    assert large_summary_stats_instance.metadata["scores"]["range"] == 8