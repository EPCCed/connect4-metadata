import geopandas as gpd
from shapely.geometry import Polygon, MultiPolygon
from hypothesis import given
from hypothesis import strategies as st

import pytest
import numpy as np
import geopandas as gpd
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from hypothesis import given, strategies as st

# def non_overlapping_polygons_strategy():
#     return st.lists(
#         st.builds(
#             Polygon,
#             st.tuples(st.floats(-180, 180), st.floats(-90, 90), st.floats(0.1, 1.0),).map(
#                 lambda params: box(params[0], params[1], params[0]+params[2], params[1]+params[2])
#             )  # construct a square box from params x, y, size
#         ),
#         min_size=1,
#         max_size=5
#     ).map(unary_union)

# @st.composite
# def non_overlapping_multipolygon_strategy(draw):
#     polygons = draw(non_overlapping_polygons_strategy())
#     if isinstance(polygons, Polygon):  # possible if union left only one
#         polygons = MultiPolygon([polygons])
#     return polygons

def convex_polygon():
    def sort_clockwise(points):
        # Calculate the centroid
        centroid = tuple(np.mean(points, axis=0))
        # Sort points by angle from the centroid
        return sorted(points, key=lambda p: np.arctan2(p[1] - centroid[1], p[0] - centroid[0]))

    return st.builds(
        Polygon,
        st.lists(
            st.tuples(st.floats(-180, 180), st.floats(-90, 90)),
            min_size=3,
            max_size=10,
            unique=True
        ).map(sort_clockwise)
    ).filter(lambda p: p.is_valid and p.area > 0)

@st.composite
def multipolygon_strategy(draw):
    polygons = draw(st.lists(convex_polygon(), min_size=2, max_size=10))
    return MultiPolygon(polygons)

@st.composite
def geodataframe_strategy(draw):
    multipolygons = draw(st.lists(multipolygon_strategy(), min_size=1, max_size=3))
    return gpd.GeoDataFrame(geometry=multipolygons)

@given(geodf=geodataframe_strategy())
def test_random_geodataframe_with_multipolygons(geodf):
    assert not geodf.empty
    for geom in geodf.geometry:
        #assert geom.is_valid, "Invalid MultiPolygon likely due to overlapping polygons"
        assert geom.geom_type == 'MultiPolygon'