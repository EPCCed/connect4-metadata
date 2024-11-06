import pytest
import yaml
import pandas as pd
from pathlib import Path

import geopandas as gpd
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union
from hypothesis import strategies as st
from hypothesis import given

test_data = {
    "name": ['John', 'Jane', 'Doe'],
    "age": [34, None, 56],  # Jane's age is missing
    "birthplace": ['Aberdeen', 'London', 'Unknown'],  # Unknown is an unknown location
    "postcode": ['AB11 5RG', 'EC4M', 'G32 7SH'],  # shortened postcode
    "region": ["North of Scotland", "England", "West of Scotland"]
}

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
    return gpd.GeoDataFrame(geometry=multipolygons)

@pytest.fixture
def data_frame() -> pd.DataFrame:
    test_data = {
        "name": ['John', 'Jane', 'Doe'],
        "age": [34, None, 56],  # Jane's age is missing
        "birthplace": ['Aberdeen', 'London', 'Unknown'],  # Unknown is an unknown location
        "postcode": ['AB11 5RG', 'EC4M', 'G32 7SH'],  # shortened postcode
        "region": ["North of Scotland", "England", "West of Scotland"]
    }
    return pd.DataFrame(test_data)

@pytest.fixture
def csv_file(tmp_path, data_frame) -> Path:
    file_path = tmp_path / "data.csv"
    data_frame.to_csv(file_path, index=False)
    return file_path

@pytest.fixture
def csv_file_str(tmp_path, data_frame) -> str:
    file_path = tmp_path / "data.csv"
    data_frame.to_csv(file_path, index=False)
    return str(file_path)

@pytest.fixture
def mapping_file() -> Path:
    tests_dir = Path(__file__).parent.resolve()
    p = tests_dir / "data/sample_names_to_geometry.geojson"
    return p.absolute()

@pytest.fixture
def specification_file(tmp_path) -> Path:
    specification = {"variables": ["age"]}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_complex(tmp_path) -> Path:
    specification = {"variables": ["age", "name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_faulty(tmp_path) -> Path:
    specification = {"variables": ["pet", "name"]}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_complex_faulty(tmp_path) -> Path:
    specification = {"variables": ["name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path