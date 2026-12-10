import pandas as pd
import sqlite3
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


connection = sqlite3.connect('voter_participation.db')


query = """
SELECT
    r.PRTAGE,
    r.PEEDUCA,
    r.PEMLR,
    r.HEFAMINC,
    r.PEMARITL,
    r.PESEX,
    r.PTDTRACE,
    p.voted
FROM Respondents r
JOIN Participation p
    ON r.respondent_id = p.respondent_id;
"""

model_df = pd.read_sql_query(query, connection)

connection.close()


#just looking
print("dataset:")
print(model_df.head())

print("\ndataset dimensions:")
print(model_df.shape)

print("\nmissing values:")
print(model_df.isnull().sum())

print("\ndistribution of voting:")
print(model_df['voted'].value_counts())

print("\npercentages of voting:")
print(model_df['voted'].value_counts(normalize=True) * 100)



#predictors + target
X = model_df.drop('voted', axis=1)
y = model_df['voted']



#SPLITTINGG
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)



#ORGANIZING TRAINING SET
print("\nTrain:")
print(X_train.shape)

print("\nTest:")
print(X_test.shape)


print("\nTraining Voting Outcome Target Distribution:")
print(y_train.value_counts(normalize=True) * 100)

print("\nTesting Voting Outcome Target Distribution:")
print(y_test.value_counts(normalize=True) * 100)





#CATEGORICAL VARS
categorical_columns = [
    'PEEDUCA',
    'PEMLR',
    'HEFAMINC',
    'PEMARITL',
    'PESEX',
    'PTDTRACE'
]

numerical_columns = ['PRTAGE']


preprocessor = ColumnTransformer(
    transformers=[
        ('categorical', OneHotEncoder(handle_unknown='ignore'), categorical_columns),
        ('numerical', 'passthrough', numerical_columns)
    ]
)


X_train_processed = preprocessor.fit_transform(X_train)


X_test_processed = preprocessor.transform(X_test)


print("\nProcessed Train:")
print(X_train_processed.shape)

print("\nProcessed Test:")
print(X_test_processed.shape)


#ACTUALLY TRAINING THE MODELS
from sklearn.linear_model import LogisticRegression

#log reg
logistic_model = LogisticRegression(max_iter=1000)

logistic_model.fit(X_train_processed, y_train)

#pred
y_pred = logistic_model.predict(X_test_processed)

y_pred = logistic_model.predict(X_test_processed)

log_nonvoter_recall = recall_score(
    y_test, y_pred, pos_label=0
)











#accurayc, precision, recall, f1
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)


print("\nLogistic Regression Evaluation Results:")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("Non-Voter Recall:", log_nonvoter_recall)
print("F1-Score:", f1)


print("\nMy Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))


print("\nClassification:")
print(classification_report(y_test, y_pred))


from sklearn.tree import DecisionTreeClassifier

#TREE
tree_model = DecisionTreeClassifier(random_state=42)

tree_model.fit(X_train_processed, y_train)

#pred
tree_pred = tree_model.predict(X_test_processed)

tree_nonvoter_recall = recall_score(
    y_test, tree_pred, pos_label=0
)





#everything at the end metrics
tree_accuracy = accuracy_score(y_test, tree_pred)
tree_precision = precision_score(y_test, tree_pred)
tree_recall = recall_score(y_test, tree_pred)
tree_f1 = f1_score(y_test, tree_pred)


print("\nDecision Tree Evaluation Results:")
print("Accuracy:", tree_accuracy)
print("Precision:", tree_precision)
print("Recall:", tree_recall)
print("Non-Voter Recall:", tree_nonvoter_recall)
print("F1-Score:", tree_f1)


print("\nMy Confusion Matrix:")
print(confusion_matrix(y_test, tree_pred))


print("\nClassification Report:")
print(classification_report(y_test, tree_pred))


#COMPARISON
comparison = pd.DataFrame({
    'Model': ['Logistic Regression', 'Decision Tree'],
    'Accuracy': [accuracy, tree_accuracy],
    'Precision': [precision, tree_precision],
    'Recall': [recall, tree_recall],
    'F1 Score': [f1, tree_f1]
})

print("\nModel Performance Comparison:")
print(comparison)


#dataframe
results_df = pd.DataFrame({
    'age': X_test['PRTAGE'].to_numpy(),
    'actual': y_test.to_numpy(),
    'logistic_prediction': y_pred,
    'tree_prediction': tree_pred
})


results_df['age_group'] = pd.cut(
    results_df['age'],
    bins=[17, 29, 44, 59, 74, 120],
    labels=['18-29', '30-44', '45-59', '60-74', '75+']
)


age_results = []

#go through each age group in results dataframe
for age_group, group in results_df.groupby('age_group', observed=True):

#add the stuff to the list 
    age_results.append({
        'age_group': age_group,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

age_results_df = pd.DataFrame(age_results)

print("\nModel Performance by Age Group:")
print(age_results_df.to_string(index=False))



#------------------------------------------------------------


#SAME FOR EDUCATION, EMPLOYEMENT, FAMILY INCOME, SEX, RACE --> the six vars!!


#EDUCATION
education_results = []

for education_level, group in results_df.assign(
    education=X_test['PEEDUCA'].to_numpy()
).groupby('education'):

    education_results.append({
        'education_level': education_level,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

education_results_df = pd.DataFrame(education_results)

print("\nModel Performance by Education Level:")
print(education_results_df.to_string(index=False))



#------------------------------------------------------------


#EMPLOYEMENT
employment_results = []

employment_data = results_df.assign(
    employment=X_test['PEMLR'].to_numpy()
)

for employment_status, group in employment_data.groupby('employment'):

    employment_results.append({
        'employment_status': employment_status,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

employment_results_df = pd.DataFrame(employment_results)

print("\nModel Performance by Employment Status:")
print(employment_results_df.to_string(index=False))




#------------------------------------------------------------


#FAM INCOME
income_results = []

income_data = results_df.assign(
    income=X_test['HEFAMINC'].to_numpy()
)

for income_category, group in income_data.groupby('income'):

    income_results.append({
        'income_category': income_category,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

income_results_df = pd.DataFrame(income_results)

print("\nModel Performance by Family Income:")
print(income_results_df.to_string(index=False))




#------------------------------------------------------------


#SEX
sex_results = []

sex_data = results_df.assign(
    sex=X_test['PESEX'].to_numpy()
)

for sex_category, group in sex_data.groupby('sex'):

    sex_results.append({
        'sex_category': sex_category,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

sex_results_df = pd.DataFrame(sex_results)

print("\nModel Performance by Sex:")
print(sex_results_df.to_string(index=False))



#------------------------------------------------------------




#RACE
race_results = []

race_data = results_df.assign(
    race=X_test['PTDTRACE'].to_numpy()
)

for race_category, group in race_data.groupby('race'):

    race_results.append({
        'race_category': race_category,
        'respondents': len(group),

        'logistic_accuracy': accuracy_score(
            group['actual'], group['logistic_prediction']
        ),

        'logistic_nonvoter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=0, zero_division=0
        ),

        'logistic_voter_recall': recall_score(
            group['actual'], group['logistic_prediction'],
            pos_label=1, zero_division=0
        ),

        'tree_accuracy': accuracy_score(
            group['actual'], group['tree_prediction']
        ),

        'tree_nonvoter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=0, zero_division=0
        ),

        'tree_voter_recall': recall_score(
            group['actual'], group['tree_prediction'],
            pos_label=1, zero_division=0
        )
    })

race_results_df = pd.DataFrame(race_results)

print("\nModel Performance by Race:")
print(race_results_df.to_string(index=False))

#DONEE