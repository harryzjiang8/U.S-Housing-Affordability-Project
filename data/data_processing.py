import pandas as pd

df = pd.read_csv('data/average_income_needed.csv')
# get all states and remove duplicates and nan
states = df['StateName'].tolist()
states = list(set(states))
states = [state for state in states if str(state) != 'nan']
states.sort()

# get every date to be used to plot
dates = df.columns[5:].tolist()

# dictionary of states and their list of average income needed for each date
dic = {}
#US = {'United States': []}
for state in states:
    dic[state] = []
    for date in dates:
        dic[state].append(df[df['StateName'] == state][date].median())

# add US as an option
dic['US'] = df.loc[0, '2012-01-31':].values.flatten().tolist()
states.insert(0, 'US')
