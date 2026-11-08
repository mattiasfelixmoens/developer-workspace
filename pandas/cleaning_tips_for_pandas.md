# Various handy cleaning tips for Pandas

## Change column in date field

````
# Change datatype birthdate
df["birthdate"] = pd.to_datetime(df["birthdate"])
````

## Change values in column
````
# Method A: Replace a single value
df['Status'] = df['Status'].replace('Pending', 'In Progress')

# Method B: Replace multiple values at once using a dictionary
df['Status'] = df['Status'].replace({'Approved': 'Yes', 'Rejected': 'No'})
````

## Remove Columns

````
# Remove a column and save a new DataFrame
df_nieuw = df.drop('kolomnaam', axis=1)

# OR: Modify the current DataFrame directly (inplace=True)
df.drop('kolomnaam', axis=1, inplace=True)

# Deleting multiple columns at once
df.drop(['kolomnaam1', 'kolomnaam2'], axis=1, inplace=True)
````