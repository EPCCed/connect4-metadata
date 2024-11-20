import pytest
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
from pathlib import Path
from typing import Generator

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
def geo_mapping() -> gpd.GeoDataFrame:
    data = {
        'birthplace': ['Aberdeen', 'London', 'Unknown'],
        'geometry': [Point(1, 1), Point(2, 2), None]
    }    
    gdf = gpd.GeoDataFrame(data, crs='EPSG:4326')
    return gdf

@pytest.fixture
def mapping_geojson_file(tmp_path: Generator, geo_mapping: gpd.GeoDataFrame) -> Path:
    file_path = tmp_path / "data.geojson"
    geo_mapping.to_file(file_path)
    return file_path