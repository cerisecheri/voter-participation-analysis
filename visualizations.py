import pandas as pd
import sqlite3
import matplotlib.pyplot as plt


#make sure to connect database here
connection = sqlite3.connect('voter_participation.db')

#overall

query = """
SELECT
    COUNT(*) AS total_respondents,
    SUM(voted) AS total_voted,
    COUNT(*) - SUM(voted) AS total_not_voted,
    ROUND(AVG(voted) * 100, 2) AS voting_percentage
FROM Participation;
"""

overall_result = pd.read_sql_query(query, connection)

print("\nResult of Overall Voting Participation:")
print(overall_result)


#education level compare

query = """
SELECT
    r.PEEDUCA AS education_level,
    COUNT(*) AS total_respondents,
    SUM(p.voted) AS total_voted,
    ROUND(AVG(p.voted) * 100, 2) AS voting_percentage
FROM Respondents r
JOIN Participation p
    ON r.respondent_id = p.respondent_id
GROUP BY r.PEEDUCA
ORDER BY r.PEEDUCA;
"""

education_result = pd.read_sql_query(query, connection)

print("\nResult of Voting Participation by Education:")
print(education_result)


#employment status compare

query = """
SELECT
    r.PEMLR AS employment_status,
    COUNT(*) AS total_respondents,
    SUM(p.voted) AS total_voted,
    ROUND(AVG(p.voted) * 100, 2) AS voting_percentage
FROM Respondents r
JOIN Participation p
    ON r.respondent_id = p.respondent_id
GROUP BY r.PEMLR
ORDER BY r.PEMLR;
"""

employment_result = pd.read_sql_query(query, connection)

print("\nResult of Voting Participation by Employment Status:")
print(employment_result)


query = """
SELECT
    r.HEFAMINC AS income_category,
    COUNT(*) AS total_respondents,
    SUM(p.voted) AS total_voted,
    ROUND(AVG(p.voted) * 100, 2) AS voting_percentage
FROM Respondents r
JOIN Participation p
    ON r.respondent_id = p.respondent_id
GROUP BY r.HEFAMINC
ORDER BY r.HEFAMINC;
"""

income_result = pd.read_sql_query(query, connection)

print("\nResult of Voting Participation by Family Income:")
print(income_result)

connection.close()


#VOTING BY FAMILY INCOME
plt.figure(figsize=(10, 6))

plt.bar(
    income_result['income_category'],
    income_result['voting_percentage']
)


plt.title('Voting Participation by Family Income Category')
plt.xlabel('Family Income Category')
plt.ylabel('Voting Participation (%)')

#range??
plt.ylim(0, 100)

plt.xticks(range(1, 17))

plt.tight_layout()
plt.show()



#BY EDUCATION
plt.figure(figsize=(10, 6))

plt.bar(
    education_result['education_level'],
    education_result['voting_percentage']
)

plt.title('Voting Participation by Education Category')
plt.xlabel('Education Category')
plt.ylabel('Voting Participation (%)')

plt.ylim(0, 100)
plt.xticks(education_result['education_level'])

plt.tight_layout()
plt.show()


# VOTING BY EMPLOYMENT STATUS
plt.figure(figsize=(10, 6))

plt.bar(
    employment_result['employment_status'],
    employment_result['voting_percentage']
)

plt.title('Voting Participation by Employment Status')
plt.xlabel('Employment Status Category')
plt.ylabel('Voting Participation (%)')

plt.ylim(0, 100)
plt.xticks(employment_result['employment_status'])

plt.tight_layout()
plt.show()