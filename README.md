## COVID-19 Data App

This application allows users to view, search, sort and manage COVID-19 data from different countries. It is designed for users who want to explore COVID-19 statistics through an interactive dashboard.

Data source: https://disease.sh/v3/covid-19/countries

## Installation

python -m pip install -r requirements.txt

python fetch_data.py

python load_data.py

## Running the app

streamlit run main.py

The Ask AI page requires an API key. Since I did not obtain an API key, I could not test this feature. The other features work without it.

## Project files

- fetch_data.py - Gets data from the API.
- load_data.py - Saves data into the database.
- main.py - Home page.
- pages/ - App pages.
- app_model/ - App functions.
- tests/ - Test files.
- requirements.txt - Required libraries.

## Testing

python -m pytest

All 11 automated tests passed. The live AI feature was not tested.