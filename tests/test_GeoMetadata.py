import pytest
import yaml
import pandas as pd
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

from enriched_metadata.GeoMetadata import GeoMetadata
from enriched_metadata.DataLoader import DataLoader

@pytest.fixture
def geo_metadata_instance_with_mapping(csv_file, geo_specification_many, mapping_file):
    dl = DataLoader()
    dq = GeoMetadata(dl, csv_file, geo_specification_many, mapping_file)
    dq.extract()
    return dq

@pytest.fixture
def geo_metadata_instance(geojson_file, geo_specification_single):
    dl = DataLoader()
    dq = GeoMetadata(dl, geojson_file, geo_specification_single)
    dq.extract()
    return dq

@pytest.fixture
def geo_specification_many(tmp_path):
    specification = {"variables": ["age", "name", "birthplace", "region", "postcode"], "metadata": {"GeoMetadata": {"variables": ["birthplace", "region", "postcode"]}}}
    file_path = tmp_path / "geo_specification_many.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def geo_specification_single(tmp_path):
    specification = {"variables": ["age", "name", "postcode"], "metadata": {"GeoMetadata": {"variables": ["postcode"]}}}
    file_path = tmp_path / "geo_specification_single.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

# TODO: investigate parameterizing with both geo_metadata_instance and geo_metadata_instance_with_mapping
def test_coverage(geo_metadata_instance):
    # TODO should test for data type ideally
    assert geo_metadata_instance.metadata["geospatial"]["spread"] is not None

def test_coverage_with_mapping(geo_metadata_instance_with_mapping):
    # TODO should test for data type ideally
    assert geo_metadata_instance_with_mapping.metadata["geospatial"]["spread"] is not None