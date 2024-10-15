import pytest
import pandas as pd
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

from enriched_metadata.GeoMetadata import GeoMetadata
from enriched_metadata.DataLoader import DataLoader

@pytest.fixture
def geo_metadata_instance(csv_file):
    dl = DataLoader()
    dq = GeoMetadata(dl, csv_file)
    dq.extract()
    return dq

