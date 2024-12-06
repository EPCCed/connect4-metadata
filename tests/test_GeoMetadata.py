import pytest
import geopandas as gpd
import pandas as pd
import numpy as np
from shapely import Geometry
from shapely.geometry import Polygon, MultiPolygon
from hypothesis import given, settings
from hypothesis import strategies as st
from pathlib import Path

from enriched_metadata.GeoMetadata import GeoMetadata

#################
##### SETUP #####
#################

def convex_polygon() -> Polygon:
    def sort_clockwise(points):
        centroid = tuple(np.mean(points, axis=0))
        return sorted(points, key=lambda p: np.arctan2(p[1] - centroid[1], p[0] - centroid[0]))

    return st.builds(
        Polygon,
        st.lists(
            st.tuples(st.integers(-50, 50), st.integers(-50, 50)),
            min_size=3,
            max_size=10,
            unique=True
        ).map(sort_clockwise)
    ).filter(lambda p: p.is_valid and p.area > 1)

@st.composite
def multipolygon_strategy(draw: st.DrawFn) -> MultiPolygon:
    polygons = draw(st.lists(convex_polygon(), min_size=2, max_size=10))
    return MultiPolygon(polygons)

@st.composite
def geodataframe_strategy(draw: st.DrawFn) -> gpd.GeoDataFrame:
    multipolygons = draw(st.lists(multipolygon_strategy(), min_size=1, max_size=3))
    names = draw(st.lists(st.text(min_size=3, max_size=10), min_size=len(multipolygons), max_size=len(multipolygons)))
    ages = draw(st.lists(st.integers(min_value=18, max_value=99), min_size=len(multipolygons), max_size=len(multipolygons)))
    
    return gpd.GeoDataFrame({
        'geometry': multipolygons,
        'name': names,
        'age': ages
    })

@pytest.fixture
def geo_metadata_instance_with_mapping(data_frame: pd.DataFrame, mapping_geojson_file: Path) -> GeoMetadata:
    specification = {"variables": ["age", "name", "birthplace", "region", "postcode"], "metadata": {"GeoMetadata": {"variables": ["birthplace"]}}}
    gm = GeoMetadata(data_frame, specification, [mapping_geojson_file])
    gm.extract()
    return gm

@pytest.fixture
def geo_metadata_instance_with_multiple_mappings(data_frame: pd.DataFrame, mapping_geojson_files: list[Path]) -> GeoMetadata:
    specification = {"variables": ["age", "name", "birthplace", "region", "postcode"], "metadata": {"GeoMetadata": {"variables": ["birthplace", "postcode"]}}}
    gm = GeoMetadata(data_frame, specification, mapping_geojson_files)
    gm.extract()
    return gm

#################
##### TESTS #####
#################

@settings(max_examples=20)
@given(gdf=geodataframe_strategy())
def test_spread_from_geometry(gdf: gpd.GeoDataFrame):
    specification = {"variables": ["age", "name", "geometry"], "metadata": {"GeoMetadata": {"variables": ["geometry"]}}}
    gm = GeoMetadata(gdf, specification)
    gm.extract()
    assert gm.metadata["spread"] is not None
    assert gm.metadata["spread"].get("geometry") is not None
    assert isinstance(gm.metadata["spread"]["geometry"], Geometry) 
    assert np.allclose(gm.metadata["spread"]["geometry"].bounds, gdf.total_bounds)

def test_spread_from_mapping(geo_metadata_instance_with_mapping: GeoMetadata):
    assert geo_metadata_instance_with_mapping.metadata["spread"] is not None
    assert geo_metadata_instance_with_mapping.metadata["spread"].get("birthplace") is not None
    assert isinstance(geo_metadata_instance_with_mapping.metadata["spread"]["birthplace"], Geometry)

def test_spread_from_multiple_mappings(geo_metadata_instance_with_multiple_mappings: GeoMetadata):
    assert geo_metadata_instance_with_multiple_mappings.metadata["spread"] is not None
    assert geo_metadata_instance_with_multiple_mappings.metadata["spread"].get("birthplace") is not None
    assert isinstance(geo_metadata_instance_with_multiple_mappings.metadata["spread"]["birthplace"], Geometry)
    assert np.allclose(geo_metadata_instance_with_multiple_mappings.metadata["spread"]["birthplace"].bounds, (1, 1, 2, 2))
    assert geo_metadata_instance_with_multiple_mappings.metadata["spread"].get("postcode") is not None
    assert isinstance(geo_metadata_instance_with_multiple_mappings.metadata["spread"]["postcode"], Geometry)
    assert np.allclose(geo_metadata_instance_with_multiple_mappings.metadata["spread"]["postcode"].bounds, (0, 0, 3, 3))

@settings(max_examples=20)
@given(gdf=geodataframe_strategy())
def test_spread_visualisation(gdf: gpd.GeoDataFrame):
    specification = {"variables": ["age", "name", "geometry"], "metadata": {"GeoMetadata": {"variables": ["geometry"]}}}
    gm = GeoMetadata(gdf, specification)
    gm.visualise()
    expected_output_filepath = Path("spread_geometry.png")
    assert expected_output_filepath.exists()
    expected_output_filepath.unlink()  # delete file