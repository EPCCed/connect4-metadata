from pathlib import Path
import pytest
import pandas as pd

from enriched_metadata.MetadataExtraction import MetadataExtraction

class TestExtraction(MetadataExtraction):
    __test__ = False  # declare that this class is not a test function
    def extract(self):
        self.metadata = {}
        self.__extract_test()

    def __extract_test(self):
        self.metadata["test"] = self.data.count().to_dict()

    def visualise(self, outdir: str | Path = "./"):
        return super().visualise(outdir)

def test_init(data_frame: pd.DataFrame):
    te = TestExtraction(data_frame)
    assert isinstance(te.data, pd.DataFrame)

def test_specification(data_frame: pd.DataFrame):
    specification = {"variables": ["age"]}
    te = TestExtraction(data_frame, specification)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_complex_specification(data_frame: pd.DataFrame):
    specification = {"variables": ["age", "name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    te = TestExtraction(data_frame, specification)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_faulty_specification(data_frame: pd.DataFrame):
    specification = {"variables": ["pet", "name"]}
    with pytest.raises(KeyError):
        _ = TestExtraction(data_frame, specification)

def test_faulty_complex_specification(data_frame: pd.DataFrame):
    specification = {"variables": ["name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    with pytest.raises(KeyError):
        _ = TestExtraction(data_frame, specification)