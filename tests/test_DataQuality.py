import pytest
import pandas as pd

from enriched_metadata.DataQuality import DataQuality

@pytest.fixture
def data_quality_instance(data_frame: pd.DataFrame) -> DataQuality:
    dq = DataQuality(data_frame)
    dq.extract()
    return dq

def test_missing_data(data_quality_instance: DataQuality):
    assert data_quality_instance.metadata["missing"]["name"] == 0 and data_quality_instance.metadata["missing"]["age"] == 1

def test_completeness(data_quality_instance: DataQuality):
    assert data_quality_instance.metadata["completeness"]["name"] == 100 and data_quality_instance.metadata["completeness"]["age"] == (2/3)*100