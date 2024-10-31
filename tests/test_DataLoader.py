import pytest
import pandas as pd
import geopandas as gpd
from hypothesis import assume, given
from hypothesis import strategies as st

from enriched_metadata.DataLoader import DataLoader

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

def test_load_csv_from_str(csv_file_str):
    dl = DataLoader()
    df = dl.load(csv_file_str)
    assert isinstance(df, pd.DataFrame)

def test_load_csv_from_path(csv_file):
    dl = DataLoader()
    df = dl.load(csv_file)
    assert isinstance(df, pd.DataFrame)

def test_load_geojson(geojson_file):
    dl = DataLoader()
    df = dl.load(geojson_file)
    assert isinstance(df, gpd.GeoDataFrame)