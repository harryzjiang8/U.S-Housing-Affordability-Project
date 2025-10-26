import pandas as pd
from data.data_processing import df

def make_city_dataframe(dates, state):
    state_df = df[df['StateName'] == state].copy()
    state_df = state_df.melt(id_vars=['RegionName'], value_vars=dates, var_name='Date', value_name='Income Needed')
    return state_df
