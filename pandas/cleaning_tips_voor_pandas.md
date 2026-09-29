# Allerlei handige cleaning tips voor Pandas

### Verander column in datum veld
````
# Change datatype geboortedatum
df["geboortedatum"] = pd.to_datetime(df["geboortedatum
````

### Vervang waardes in column
````
# Method A: Replace a single value
df['Status'] = df['Status'].replace('Pending', 'In Progress')

# Method B: Replace multiple values at once using a dictionary
df['Status'] = df['Status'].replace({'Approved': 'Yes', 'Rejected': 'No'})
````

### Columen verwijderen
````
# Kolom verwijderen en een nieuw DataFrame opslaan
df_nieuw = df.drop('kolomnaam', axis=1)

# OF: Wijzig direct het huidige DataFrame (inplace=True)
df.drop('kolomnaam', axis=1, inplace=True)

# Meerdere kolommen tegelijk verwijderen
df.drop(['kolomnaam1', 'kolomnaam2'], axis=1, inplace=True)
````