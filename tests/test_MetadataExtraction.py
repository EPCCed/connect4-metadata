import pytest
import pandas as pd

from enriched_metadata.MetadataExtraction import MetadataExtraction

class TestExtraction(MetadataExtraction):
    def extract(self):
        self.metadata = {}
        self.__extract_test()

    def __extract_test(self):
        self.metadata["test"] = self.data.count().to_dict()

def test_init(data_frame):
    te = TestExtraction(data_frame)
    assert isinstance(te.data, pd.DataFrame)

def test_specification(data_frame):
    specification = {"variables": ["age"]}
    te = TestExtraction(data_frame, specification)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_complex_specification(data_frame):
    specification = {"variables": ["age", "name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    te = TestExtraction(data_frame, specification)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_faulty_specification(data_frame):
    specification = {"variables": ["pet", "name"]}
    with pytest.raises(KeyError):
        te = TestExtraction(data_frame, specification)

def test_faulty_complex_specification(data_frame):
    specification = {"variables": ["name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    with pytest.raises(KeyError):
        te = TestExtraction(data_frame, specification)