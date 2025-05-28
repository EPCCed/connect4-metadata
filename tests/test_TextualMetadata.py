import pytest
import pandas as pd

from enriched_metadata.TextualMetadata import TextualMetadata

@pytest.fixture
def textual_metadata_instance(data_frame: pd.DataFrame) -> TextualMetadata:
    specification = {"variables": ["birthplace", "region"]}
    dq = TextualMetadata(data_frame, specification)
    dq.extract()
    return dq

def test_categories_format(textual_metadata_instance: TextualMetadata):
    assert isinstance(textual_metadata_instance.metadata["categories"]["birthplace"], list)
    assert isinstance(textual_metadata_instance.metadata["categories"]["region"], list)
