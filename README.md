# How to Run the Project

## 1. Download the Dataset

This project uses the U.S. Census Bureau's November 2024 CPS Voting and Registration Supplement.
To download the dataset, 

- Visit the [Census Bureau dataset page](https://www.census.gov/data/datasets/2024/demo/cps/cps-voting.html).
- Find November 2024 CPS Supplement data files and download the CSV file.
- The downloaded file should show up as `nov24pub.csv`.
- The file should then be placed inside the project's `data` folder:

  `data/nov24pub.csv`

## 2. Technical Documentation

To understand the variables used, you can access The official Census Bureau technical documentation here:

[November 2024 CPS Technical Documentation (PDF)](https://www2.census.gov/programs-surveys/cps/techdocs/cpsnov24.pdf)

This document gives information about the dataset's structure, variable descriptions, and numerical codes.

## 3. Install Required Libraries

Make sure Python 3 is installed.

Install the required libraries by running:
python3 -m pip install pandas matplotlib scikit-learn

## 4. Folder Structure 
- Voter-Participation-Analysis : this is the main folder --> holds main.py, visualizations.py, modeling.py, voter_participation.db
- data : this is a folder inside the main folder --> holds nov24pub.csv


## 5. Run the Scripts
Open a terminal in the main project directory and run the following scripts in order:
1. main.py: python3 main.py
This loads and processes the CSV dataset and creates the SQLite database (voter_participation.db).
2. visualizations.py: python3 visualizations.py
This executes SQL queries and displays the data visualizations.
4. modeling.py: python3 modeling.py
This retrieves the data from the SQLite database, trains the models, and shows their evaluation results and subgroup analyses.

## 6. Notes
- CSV file must be located inside the data folder
- Make sure to run main.py first. All other files depend on this one to set up the process.  

