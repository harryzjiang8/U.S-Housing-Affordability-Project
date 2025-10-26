import pandas as pd

from data.abbreviations import state_abbreviations

state_income_by_year = {} # year:[list of state incomes]
states = [state for state in state_abbreviations.keys()]
years = [year for year in range(2012, 2024)]

# fill state_income_by_year with list of incomes per year for each state
for year in years:
    df = pd.read_csv('data/state median income/ACSST5Y'+ str(year) +'.csv')
    state_income_by_year[year] = []
    for state in states[1:]:
        state_income_by_year[year].append(df.loc[11, state+'!!Households!!Estimate'])

state_incomes = {}
# using the alphabetical order of both lists
index = 0
for state in states[1:]:
    state_incomes[state] = []
    for year in years:
        state_incomes[state].append(state_income_by_year[year][index])
    index += 1

# dataframe for United States
df = pd.read_csv('data/state median income/MEHOINUSA672N.csv')
state_incomes['United States'] = df.loc[28:, 'MEHOINUSA672N']
