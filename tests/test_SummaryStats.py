import pytest
import pandas as pd
import numpy as np

from enriched_metadata.summary_stats import SummaryStats

@pytest.fixture
def summary_stats_instance(data_frame: pd.DataFrame) -> SummaryStats:
    ss = SummaryStats(data_frame)
    ss.extract()
    return ss

@pytest.fixture
def large_summary_stats_instance(large_data_frame: pd.DataFrame) -> SummaryStats:
    ss = SummaryStats(large_data_frame)
    ss.extract()
    return ss

def test_numerical_descriptive_stats(summary_stats_instance: SummaryStats):

    assert np.isnan(summary_stats_instance.metadata["scores"]["count"])
    assert summary_stats_instance.metadata["scores"]["mean"] == 4
    assert summary_stats_instance.metadata["scores"]["std"] == 1
    assert summary_stats_instance.metadata["scores"]["min"] == 3
    assert summary_stats_instance.metadata["scores"]["25%"] == 3.5
    assert summary_stats_instance.metadata["scores"]["50%"] == 4
    assert summary_stats_instance.metadata["scores"]["75%"] == 4.5
    assert summary_stats_instance.metadata["scores"]["max"] == 5

def test_large_descriptive_stats(large_summary_stats_instance: SummaryStats):

    assert large_summary_stats_instance.metadata["scores"]["std"] == 3
    assert large_summary_stats_instance.metadata["name"]["count"] == 11
    assert large_summary_stats_instance.metadata["name"]["unique"] == 11
    assert np.isnan(large_summary_stats_instance.metadata["name"]["freq"])
    assert np.isnan(large_summary_stats_instance.metadata["region"]["unique"])
    assert large_summary_stats_instance.metadata["region"]["freq"] == 11
