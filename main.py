import pandas as pd
import sqlite3

# Load the CPS dataset
df = pd.read_csv('data/nov24pub.csv')

# Display the first five rows
print(df.head())

# Display the number of rows and columns
print(df.shape)

# Display all column names
print(df.columns.tolist())

# Display dataset information
df.info()

# Examine voting participation responses
print(df['PES1'].value_counts().sort_index())

# Check the percentage of each response
print(df['PES1'].value_counts(normalize=True).sort_index() * 100)

# Examine respondent ages
print(df['PRTAGE'].value_counts().sort_index())

# Check the age range
print(df['PRTAGE'].min())
print(df['PRTAGE'].max())

# Identify citizenship columns
citizenship_columns = [col for col in df.columns if "CIT" in col]
print(citizenship_columns)

# Examine citizenship responses
print("PRCITSHP:")
print(df['PRCITSHP'].value_counts().sort_index())

print("\nPRCITFLG:")
print(df['PRCITFLG'].value_counts().sort_index())


#CLEANED DATASET

model_df = df[
    (df['PRTAGE'] >= 18) &
    (df['PRCITSHP'].isin([1, 2, 3, 4])) &
    (df['PES1'].isin([1, 2]))
].copy()


# TO binary target
model_df['voted'] = model_df['PES1'].map({
    1: 1,
    2: 0
})

# Display the cleaned dataset information
print("\ncleaned dataset:")
print(model_df.shape)

print("\ncount voted:")
print(model_df['voted'].value_counts())

print("\npercentage voted:")
print(model_df['voted'].value_counts(normalize=True) * 100)



# Examine the predictor variables
predictors = [
    'PRTAGE',
    'PEEDUCA',
    'PEMLR',
    'HEFAMINC',
    'PEMARITL',
    'PESEX',
    'PTDTRACE'
]

for column in predictors:
    print(f"\n{column}:")
    print(model_df[column].value_counts().sort_index())


#EXPLORE family income categories
print("\nHEFAMINC:")
print(model_df['HEFAMINC'].value_counts().sort_index())


#VARS NOW

selected_columns = [
    'PRTAGE',
    'PEEDUCA',
    'PEMLR',
    'HEFAMINC',
    'PEMARITL',
    'PESEX',
    'PTDTRACE',
    'voted'
]

final_df = model_df[selected_columns].copy()


print("\nfinal dataset:")
print(final_df.head())

print("\ndataset dimensions:")
print(final_df.shape)

# Check for missing values
print("\nmissing values:")
print(final_df.isnull().sum())

# Check voting outcome distribution
print("\ndistribution of target variable:")
print(final_df['voted'].value_counts())






#CREATE SQLITE DATABASE
connection = sqlite3.connect('voter_participation.db')

# Create a copy of the final dataset
database_df = final_df.copy()

# Generate respondent IDs
database_df.insert(
    0,
    'respondent_id',
    range(1, len(database_df) + 1)
)

# Create the Respondents table

respondents_df = database_df[
    [
        'respondent_id',
        'PRTAGE',
        'PEEDUCA',
        'PEMLR',
        'HEFAMINC',
        'PEMARITL',
        'PESEX',
        'PTDTRACE'
    ]
]

respondents_df.to_sql(
    'Respondents',
    connection,
    if_exists='replace',
    index=False
)

# Create the Participation table

participation_df = database_df[
    ['respondent_id', 'voted']
]

participation_df.to_sql(
    'Participation',
    connection,
    if_exists='replace',
    index=False
)


print(pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table';",
    connection
))

#making sure number is correct!!!
connection = sqlite3.connect('voter_participation.db')

print("\nRespondents:")
print(pd.read_sql_query(
    "SELECT * FROM Respondents LIMIT 5;",
    connection
))

print("\nParticipation:")
print(pd.read_sql_query(
    "SELECT * FROM Participation LIMIT 5;",
    connection
))

print("\ncount records:")
print(pd.read_sql_query(
    """
    SELECT COUNT(*) AS total_respondents
    FROM Respondents;
    """,
    connection
))

print(pd.read_sql_query(
    """
    SELECT COUNT(*) AS total_participation_records
    FROM Participation;
    """,
    connection
))


