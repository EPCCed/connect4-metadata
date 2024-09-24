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

def test_missing_data(csv_file):
    dl = DataLoader()
    dq = DataQuality(dl, csv_file)
    dq.extract()
    assert dq.metadata["missing"]["name"] == 0 and dq.metadata["missing"]["age"] == 1
    assert dq.metadata["completeness"]["name"] == 100 and dq.metadata["completeness"]["age"] == (2/3)*100