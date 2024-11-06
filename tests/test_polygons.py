import pandas as pd
import geopandas as gpd
import random
from shapely.geometry import Polygon, Point, MultiPolygon, box
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

import pytest
import geopandas as gpd
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from hypothesis import given, strategies as st
import random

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
    return gpd.GeoDataFrame(geometry=multipolygons)

@given(geodf=geodataframe_strategy())
def test_random_geodataframe_with_multipolygons(geodf):
    assert not geodf.empty
    for geom in geodf.geometry:
        assert geom.is_valid  # Check if the generated MultiPolygons are valid
        assert geom.geom_type == 'MultiPolygon'