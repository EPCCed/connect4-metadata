import pytest
import yaml
import pandas as pd
from pathlib import Path

@pytest.fixture
def csv_file(tmp_path) -> Path:
    data = pd.DataFrame({
        'name': ['John', 'Jane', 'Doe'],
        'age': [34, None, 56]  # Jane's age is missing
    })
    file_path = tmp_path / "data.csv"
    data.to_csv(file_path, index=False)
    return file_path

@pytest.fixture
def csv_file_str(tmp_path) -> str:
    data = pd.DataFrame({
        'name': ['John', 'Jane', 'Doe'],
        'age': [34, None, 56]  # Jane's age is missing
    })
    file_path = tmp_path / "data.csv"
    data.to_csv(file_path, index=False)
    return str(file_path)

@pytest.fixture
def specification_file(tmp_path) -> Path:
    specification = {"variables": ["age"]}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_complex(tmp_path) -> Path:
    specification = {"variables": ["age", "name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_faulty(tmp_path) -> Path:
    specification = {"variables": ["pet", "name"]}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path

@pytest.fixture
def specification_file_complex_faulty(tmp_path) -> Path:
    specification = {"variables": ["name"], "metadata": {"TestExtraction": {"variables": ["age"]}}}
    file_path = tmp_path / "specification.yaml"
    with open(file_path, "w") as sf:
        yaml.safe_dump(specification, sf)
    return file_path