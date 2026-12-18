# Importing required libraries.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Now we are opening the CSV file in read mode using Pandas
df= pd.read_csv("zomato_data.csv")  # df stands for data frame. Pandas deliver data either in series or data frame.

# It will show us the upper 10 entries from the CSV file
print(df.head(10))

# This code us the total numbers of rows and columns in the CSV file
print(df.shape)

df.info()
print(df.describe(include= "all"))

# Data Cleaning and Preparation

# 1. Convert the rate column to a numeric data type 
# (Python interpret rate as string but for analysis we need to convert it to float since it contains decimal value.)

def handleRate(value):
    value = str(value). split('/')
    value= value[0]
    return float(value)
df['Rate'] = df['Rate'].apply(handleRate)
print(df.head())

df.info()

# 2. Standardize Column Names

df.columns= df.columns.str.lower()
df.info()

print(df.columns)

# 3. Rename the cost column

df.rename (
    columns= {'approx_cost(for two people)' : 'approx_cost'},
    inplace= True
)
print(df.columns)

# 4. Checking for missing values and duplicate records.

print("Missing Values:", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

# Now data cleaning is done. We will move to the analysis part.

# 5. Exploratory Data Analysis (EDA)

# 1. How many customer votes has each restaurant type received?

grouped_data = df.groupby('listed_in(type)')['votes'].sum()

print(grouped_data)

# 2. How many restaurants offer table booking?

result= df['book_table'].value_counts()
print(result)

# If we want to make a pie chart then we need to use below mentioned code.
print(result.plot.pie(autopct = '%1.1f%%'))
plt.title("Table Booking Availability") # Matlplotlib 
plt.show()

# 3. Which five restaurants have the highest number of votes?

top5= df.nlargest(5, 'votes')
print(top5 [['restaurant name', 'votes']])

top5.plot.barh(x= 'restaurant name', y= 'votes', legend= False)
plt.show()

# 4. Is there a relationship between restaurant ratings and customer votes?
# Scatter chart used to identify the relationship between two numeric values column.

print(df.head())

plt.scatter(df['rate'], df['votes']) # Matplotlib
plt.xlabel("Rating")
plt.ylabel("Votes")
plt.show()

# 5. What is the average rating for each restaurant type?

result= df.groupby('listed_in(type)') ['rate'].mean()
print(result.sort_values(ascending= False))

# 6. What type of restaurant do the majority of customers order from?

sns.countplot(x= df['listed_in(type)'])
plt.xlabel("Type of Restaurant")
plt.ylabel("Count of Restaurant")

# 7. What ratings do restaurants most commonly receive?

plt.hist(df['rate'], bins= 10)
plt.title("Rating Distribution")
plt.show()

# 8. Which restaurant type has the highest average cost for two people?

result = df.groupby('listed_in(type)')['approx_cost'].mean()
print(result.sort_values(ascending= False))

# 9. Which order mode — online or offline — gets better ratings?
df.head()

sns.boxplot(x='online_order', y='rate', data= df)
plt.show()

# 10. Which restaurant types have more offline-ordering records?

pivot_table = df.pivot_table(
    index= 'listed_in(type)',
    columns= 'online_order',
    aggfunc= 'size',
    fill_value= 0)

print(pivot_table)

sns.heatmap(
    pivot_table, annot= True, cmap="YlGnBu", fmt= 'd')
plt.title('Heatmap')
plt.xlabel("Online Order")
plt.ylabel("Listed In (Type)")
plt.show()


            