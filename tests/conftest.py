import pytest
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point, Polygon
from pathlib import Path
from typing import Generator

@pytest.fixture
def data_frame() -> pd.DataFrame:
    test_data = {
        "name": ['John', 'Jane', 'Doe'],
        "age": [34, None, 56],  # Jane's age is missing
        "birthplace": ['Aberdeen', 'London', 'Unknown'],  # Unknown is an unknown location
        "postcode": ['AB11 5RG', 'EC4M', 'G32 7SH'],  # shortened postcode
        "region": ["North of Scotland", "England", "West of Scotland"],
        "scores": [3, 4, 5],
        "dates": ["2025-05-01", "2024-04-01", "2025-04-05"],
        "incomplete_dates": ["2025-05-01", "2025-05-01", None],
        "not_enough_dates": ["2025-05-01", "response 1", "response 2"]
    }
    return pd.DataFrame(test_data)

@pytest.fixture
def large_data_frame() -> pd.DataFrame:

    # SDC means that some stats from fewer than 10 values will always be NaN, so need a bigger dataset to test stuff

    test_data = {
        "name": ['Bob', 'Bill', 'Rob', 'Jim', 'Ben', 'Jack', 'Will', 'Jake', 'Joe', 'Jed', 'Joel'],
        "scores": [1, 1, 1, 1, 1, 1, 2, 3, 5, 8, 9],
        "region": ["Canada", "Canada", "Canada", "Canada", "Canada", "Canada", "Canada", "Canada", "Canada", "Canada", "Canada"],
        "dates": ["2025-05-01", "2025-05-03", "2025-04-07", "2025-05-10", "2025-05-23", "2025-04-17", "2025-05-06", "2025-05-03", "2025-04-07", "2025-05-27", "2025-04-10"]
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

@pytest.fixture
def geo_mappings(geo_mapping: gpd.GeoDataFrame) -> list[gpd.GeoDataFrame]:
    birthplace = geo_mapping
    postcode_data = {
        'postcode': ['AB11 5RG', 'EC4M', 'G32 7SH'],
        'geometry': [
            Polygon([(1, 1), (1, 2), (2, 2), (2, 1), (1, 1)]),
            Polygon([(2, 2), (2, 3), (3, 2), (2, 2)]),
            Polygon([(0, 0), (0, 2), (1, 2), (0, 0)])
        ]
    }
    postcode = gpd.GeoDataFrame(postcode_data, crs='EPSG:3857')
    return [birthplace, postcode]

@pytest.fixture
def mapping_geojson_files(tmp_path: Generator, geo_mappings: list[gpd.GeoDataFrame]) -> list[Path]:
    paths = []
    for i, m in enumerate(geo_mappings):
        file_path = tmp_path / f"data_{i}.geojson"
        m.to_file(file_path)
        paths.append(file_path)
    return paths