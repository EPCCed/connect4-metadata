from pathlib import Path

from pandas import DataFrame
import geopandas as gpd
from geopandas import GeoDataFrame

import matplotlib
matplotlib.use("Agg")  # non-interactive backend
import matplotlib.pyplot as plt

from enriched_metadata.MetadataExtraction import MetadataExtraction

class GeoMetadata(MetadataExtraction):

    def __init__(self, data: DataFrame | GeoDataFrame, config: dict = None, mappings: list[str] | list[Path] = None) -> None:
        """Data processing for geospatial metadata.

        Args:
            data (pd.DataFrame | gpd.GeoDataFrame): source data loaded into appropriate data frame
            config (dict, optional): configuration of variables.
            mappings (list[str] | list[Path], optional): path to mapping files to map identifiers to geometry
        """
        super().__init__(data, config)
        # map named identifiers to boundaries
        if mappings is not None:
            self.identifier_to_geometry = []
            self.crs = None
            for m in mappings:
                self.identifier_to_geometry.append(gpd.read_file(m))
                if self.crs is None:
                    self.crs = self.identifier_to_geometry[-1].crs
        else:
            self.identifier_to_geometry = None
            self.crs = self.data.crs

    def extract(self):
        """Derive geo-spatial metadata:
        - spread: outer bounds
        """
        self.__extract_spread()

    def __extract_spread(self):
        """Determine outer bounds of geo-spatial variable."""
        self.metadata["spread"] = {}
        if self.identifier_to_geometry is not None:
            for m in self.identifier_to_geometry:
                # determine mapping column
                mapping_column_name = set(m.columns).intersection(set(self.data))
                if len(mapping_column_name) != 1:
                    raise ValueError("Mapping file must contain exactly one matching column for source data.")
                mapping_column_name = list(mapping_column_name)[0]
                m["covered"] = m[f"{mapping_column_name}"].isin(self.data[f"{mapping_column_name}"])
                # keep only covered and unique geometries
                coverage_unique = m[m.covered].geometry.unique()
                self.metadata["spread"][mapping_column_name] = coverage_unique.union_all()
        else:
            coverage_unique = self.data.geometry.unique()
            self.metadata["spread"]["geometry"] = coverage_unique.union_all()

    def __extract_bounds(self):
        pass

    def visualise(self,  outdir: str | Path = "./"):
        """Visualise geo-spatial metadata:
        - spread: outer bounds

        Args:
            outdir (str | Path, optional): Directory to store visualisation outputs in. Defaults to "./".
        """
        self.__visualise_spread(outdir)

    def __visualise_spread(self,  outdir: str | Path = "./"):
        """Create a mapplot visualising the spread geometry at './spread.png'.

        Args:
            outdir (str | Path, optional): Directory to store visualisation outputs in. Defaults to "./".
        """
        spread = self.metadata.get("spread")
        if not spread:  # extraction might not have run yet
            self.__extract_spread()
            spread = self.metadata.get("spread")
            assert spread is not None and spread != {}, "No spread geometry data to visualise."
        for feature_name, feature_spread in spread.items():
            gs = gpd.GeoSeries(feature_spread, crs=self.crs)
            ax = gs.plot()
            fig = ax.get_figure()
            filename = outdir / Path(f"spread_{feature_name}.png")
            fig.savefig(filename, transparent=True)
            plt.close(fig)
