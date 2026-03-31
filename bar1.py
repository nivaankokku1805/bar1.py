import pandas as pd
import matplotlib.pyplot as plt

countries_df = pd.read_csv('countries.csv')
countries = countries_df
countries.head(3)
print(countries.head(3))

c_52 = countries.loc[countries['year'] == '1952']
c_52.head()
print(c_52.head())

c_07 = countries.loc[countries['year'] == '2007']
c_07.head()
print(c_07.head())


type(c_52)

c_merge = c_52.merge(c_07, left_on='country', right_on='country')
c_merge.head()
print(c_merge.head())

c_merge.drop(['year_x', 'year_y'], axis=1,)
c_merge.head()
print(c_merge.head())

c_merge['population_growth'] = c_merge['population_y'] - c_merge['population_x']
c_merge.head()
print(c_merge.head())

31889923 - 8425333

c_merge.shape, type(c_merge)

c_merge = c_merge.sort_values('population_growth', ascending=False).head(10)
c_merge.head(10)

names = ['United States', 'India', 'China', 'Indonesia', 'Brazil', 'Pakistan', 'Nigeria', 'Bangladesh', 'Russia', 'Mexico', 'Japan', 'Ethiopia', 'Philippines', 'Egypt', 'Vietnam', 'Germany', 'Turkey', 'Iran', 'Thailand', 'United Kingdom', 'France', 'Italy', 'Myanmar', 'South Africa', 'South Korea', 'Colombia', 'Spain', 'Ukraine', 'Argentina', 'Algeria', 'Sudan', 'Iraq', 'Afghanistan', 'Poland', 'Canada', 'Morocco', 'Saudi Arabia', 'Uzbekistan', 'Peru', 'Venezuela']

pop_grow = (c_merge['population_growth']/ 10**6)

