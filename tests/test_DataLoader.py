import pytest
import pandas as pd
import geopandas as gpd
from hypothesis import assume, given
from hypothesis import strategies as st
from pathlib import Path
from shapely.geometry import Point

from enriched_metadata.DataLoader import DataLoader

@pytest.fixture
def csv_file(tmp_path, data_frame) -> Path:
    file_path = tmp_path / "data.csv"
    data_frame.to_csv(file_path, index=False)
    return file_path

@given(st.text())
def test_load_invalid(path):
    assume(not path.endswith(".csv"))
    dl = DataLoader()
    with pytest.raises(ValueError):
        dl.load(path)

def test_format_not_allowed(csv_file):
    dl = DataLoader(allowed_formats=[])
    with pytest.raises(ValueError):
        dl.load(csv_file)

def test_load_csv_from_str(csv_file):
    dl = DataLoader()
    df = dl.load(str(csv_file))
    assert isinstance(df, pd.DataFrame)

def test_load_csv_from_path(csv_file):
    dl = DataLoader()
    df = dl.load(csv_file)
    assert isinstance(df, pd.DataFrame)

def test_load_geojson(mapping_geojson_file):
    dl = DataLoader()
    gdf = dl.load(mapping_geojson_file)
    assert isinstance(gdf, gpd.GeoDataFrame)
    assert len(gdf) == 3
    assert list(gdf['birthplace']) == ['Aberdeen', 'London', 'Unknown']
    assert gdf.crs.to_string() == 'EPSG:4326'