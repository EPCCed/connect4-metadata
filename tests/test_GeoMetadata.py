import pytest
import yaml
import pandas as pd
import geopandas as gpd
from shapely.geometry import Polygon, Point, MultiPolygon, box
from shapely.ops import unary_union
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames
from pathlib import Path

from enriched_metadata.GeoMetadata import GeoMetadata
from enriched_metadata.DataLoader import DataLoader

def non_overlapping_polygons_strategy():
    return st.lists(
        st.builds(
            Polygon,
            st.tuples(st.floats(-180, 180), st.floats(-90, 90), st.floats(0.1, 1.0),).map(
                lambda params: box(params[0], params[1], params[0]+params[2], params[1]+params[2])
            )  # construct a square box from params x, y, size
        ),
        min_size=1,
        max_size=5
    ).map(unary_union)

@st.composite
def multipolygon_strategy(draw):
    polygons = draw(non_overlapping_polygons_strategy())
    if isinstance(polygons, Polygon):  # possible if union left only one
        polygons = MultiPolygon([polygons])
    return polygons

@st.composite
def geodataframe_strategy(draw):
    multipolygons = draw(st.lists(multipolygon_strategy(), min_size=1, max_size=3))
    names = draw(st.lists(st.text(min_size=3, max_size=10), min_size=len(multipolygons), max_size=len(multipolygons)))
    ages = draw(st.lists(st.integers(min_value=18, max_value=99), min_size=len(multipolygons), max_size=len(multipolygons)))
    
    return gpd.GeoDataFrame({
        'geometry': multipolygons,
        'name': names,
        'age': ages
    })

# TODO fixtures:
# - mapping files from geodataframe_strategy
# - a geoJSON file from geodataframe_strategy
# - a CSV file which matches the mapping files

# TODO tests:
# - spread from a pd.DataFrame with multiple geo entries (e.g. checking total_bounds, or area)
# - spread from a GeoDataFrame

# the multipolygons don't need to be valid, maybe

@pytest.fixture(scope="session")
def geojson_path(tmp_path) -> Path:
    return tmp_path / "data.geojson"

@pytest.fixture
def geo_metadata_instance_with_mapping(csv_file, geo_specification_many, mapping_file):
    dl = DataLoader()
    dq = GeoMetadata(dl, csv_file, geo_specification_many, mapping_file)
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
    specification = {"variables": ["age", "name", "geometry"], "metadata": {"GeoMetadata": {"variables": ["geometry"]}}}
    file_path = tmp_path / "geo_specification_single.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@given(gdf=geodataframe_strategy)
def test_coverage(geojson_path, gdf):
    dl = DataLoader()
    #geojson_path = tmp_path / "data.geojson"
    gdf.to_file(geojson_path)
    gm = GeoMetadata(dl, geojson_path, geo_specification_single)
    gm.extract()
    assert gm.metadata["spread"] is not None

# def test_coverage_with_mapping(geo_metadata_instance_with_mapping):
#     # TODO should test for data type ideally
#     assert geo_metadata_instance_with_mapping.metadata["spread"] is not None