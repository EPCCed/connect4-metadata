import pytest
import pandas as pd

from enriched_metadata.TextualMetadata import TextualMetadata

@pytest.fixture
def textual_metadata_instance(data_frame: pd.DataFrame) -> TextualMetadata:
    dq = TextualMetadata(data_frame)
    dq.extract()
    return dq

def test_categories_format(textual_metadata_instance: TextualMetadata):
    assert isinstance(textual_metadata_instance.metadata["categories"], pd.Series)
