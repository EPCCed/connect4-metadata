import pytest
import pandas as pd
from hypothesis import assume, given
from hypothesis import strategies as st
from hypothesis.extra.pandas import column, data_frames

from enriched_metadata.DataQuality import DataQuality
from enriched_metadata.DataLoader import DataLoader

from enriched_metadata.MetadataExtraction import MetadataExtraction

class TestExtraction(MetadataExtraction):
    def extract(self):
        self.metadata = {}
        self.__extract_test()

    def __extract_test(self):
        self.metadata["test"] = self.data.count().to_dict()

def test_init_from_csv(csv_file):
    dl = DataLoader()
    te = TestExtraction(dl, csv_file)
    assert isinstance(te.data, pd.DataFrame)

def test_specification(csv_file, specification_file):
    dl = DataLoader()
    te = TestExtraction(dl, csv_file, specification_file)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_complex_specification(csv_file, specification_file_complex):
    dl = DataLoader()
    te = TestExtraction(dl, csv_file, specification_file_complex)
    te.extract()
    assert "name" not in te.metadata["test"].keys()

def test_faulty_specification(csv_file, specification_file_faulty):
    dl = DataLoader()
    with pytest.raises(KeyError):
        te = TestExtraction(dl, csv_file, specification_file_faulty)

def test_faulty_complex_specification(csv_file, specification_file_complex_faulty):
    dl = DataLoader()
    with pytest.raises(KeyError):
        te = TestExtraction(dl, csv_file, specification_file_complex_faulty)