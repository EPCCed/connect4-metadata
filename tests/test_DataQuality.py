import pytest
import pandas as pd
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

from enriched_metadata.DataQuality import DataQuality
from enriched_metadata.DataLoader import DataLoader

def test_init_from_csv(csv_file):
    dl = DataLoader()
    dq = DataQuality(dl, csv_file)
    assert isinstance(dq.data, pd.DataFrame)

def test_specification(csv_file, specification_file):
    dl = DataLoader()
    dq = DataQuality(dl, csv_file, specification_file)
    dq.extract()
    assert "name" not in dq.metadata["missing"].keys()

@pytest.fixture
def data_quality_instance(csv_file):
    dl = DataLoader()
    dq = DataQuality(dl, csv_file)
    dq.extract()
    return dq

def test_missing_data(data_quality_instance):
    assert data_quality_instance.metadata["missing"]["name"] == 0 and data_quality_instance.metadata["missing"]["age"] == 1

def test_completeness(data_quality_instance):
    assert data_quality_instance.metadata["completeness"]["name"] == 100 and data_quality_instance.metadata["completeness"]["age"] == (2/3)*100