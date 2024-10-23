import pytest
import yaml
import pandas as pd
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

from enriched_metadata.GeoMetadata import GeoMetadata
from enriched_metadata.DataLoader import DataLoader

@pytest.fixture
def geo_metadata_instance(csv_file, geo_specification, mapping_file):
    dl = DataLoader()
    # TODO: load from a specification file
    dq = GeoMetadata(dl, csv_file, geo_specification, mapping_file)
    dq.extract()
    return dq

@pytest.fixture
def geo_specification(tmp_path):
    specification = {"variables": ["age", "name", "birthplace", "region", "postcode"], "metadata": {"GeoMetadata": {"variables": ["birthplace", "region", "postcode"]}}}
    file_path = tmp_path / "geo_specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

def test_coverage(geo_metadata_instance):
    # TODO should test for data type ideally
    assert geo_metadata_instance.metadata["geospatial"]["spread"] is not None