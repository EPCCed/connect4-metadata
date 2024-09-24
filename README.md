
# Connect4: Enriched Metadata

Semi-automatic methods for extracting rich metadata from restriced access data.

## Open datasets for testing

Decided to store these in `./open_data/` which is not tracked in this repository.
Choosing a different location should not be a problem, the data location should be configurable.

- [IBM wildfire dataset](https://developer.ibm.com/exchanges/data/all/spot-challenge-wildfires/): click "Get this dataset" and extract the resulting data and the zip-files contained within.
- [Open Data Scotland](https://opendata.scot): CSV files available for download
  - [Cancer Mortality](https://opendata.scot/datasets/public+health+scotland-cancer+mortality/), specifically *Mortality by Council Area*
  - [Cancer Waiting Times](https://opendata.scot/datasets/public+health+scotland-cancer+waiting+times/)
  - [A&E Attendances](https://opendata.scot/datasets/glasgow+city+council-a%2526e+attendances/), available as CSV but also GeoJSON (not available on 19/9 as being updated, check back later)
  - [Annual Cancer Incidence](https://opendata.scot/datasets/public+health+scotland-annual+cancer+incidence/), specifically *Incidence by Cancer Network Region*
  - [Cancer Registrations (1997 to 2009)](https://statistics.gov.scot/data/cancer-registrations)

## How to contribute

### Installation

Clone this repository.
Then, install the listed [requirements](./requirements.txt) (preferably in a virtual environment) using `pip install -r requirements.txt`. 
To verify the install, run `pytest tests/` and check that all tests pass.

### Git workflow

Pick an issue and create a draft merge request for it.
Fetch the resulting branch and commit to it locally.
When the implementation is complete and all tests pass, mark the merge request as *ready*.
Feel free to request a review or merge.

### Adding a new data source type

First, add a test for the new source type in [`test_DataLoader.py`](./tests/test_DataLoader.py).
If appropriate, adjust the `assume` statement in the `test_load_invalid` function.
It might be helpful to define the input in [`conftest.py`](./tests/conftest.py), similar to the way the `csv_file` is constructed there.
Check that the added tests fail.

In [DataLoader.py](./enriched_metadata/DataLoader.py), add the new source type to the default `self.allowed_formats`. 
Adjust `self.load()` to recognise the type of data source.
The data loading itself should take place in a private method such as `self.__read_from_file()`.
Remember to modify the type hints and docstrings of existing methods to reflect the changes.

### Adding a new metadata type

Add a new class that inherits from the [`MetadataExtraction`](./enriched_metadata/MetadataExtraction.py) class.
Next, add tests for the new class.
Check that they fail.

Implement the `extract()` method, and optionally the `visualise()` method if needed.

:construction: An example will be added soon.

## Acknowledgements

Connect 4 is a one-year project funded by the Economic and Social Research Council, under the “Future data services: pilots to enhance data services for the future” programme (ES/Z502972/1). It is led by [EPCC](https://www.epcc.ed.ac.uk/) at the University of Edinburgh with partners [Research Data Scotland](https://www.researchdata.scot/), the [Office for National Statistics](https://www.ons.gov.uk/aboutus/whatwedo/statistics/requestingstatistics/secureresearchservice), [Public Health Scotland](https://publichealthscotland.scot/services/data-research-and-innovation-services/) and [National Records of Scotland](https://www.nrscotland.gov.uk/).
