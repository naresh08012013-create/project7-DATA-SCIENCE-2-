import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = sns.load_dataset('penguins')
print('actual dataset:')
print(df.head(10))
print('\n are missing values present?')
print(df.isnull().any())
print('\n total missing values in each column:')
print(df.isnull().sum())
plt.figure(figsize=(10,6))
sns.heatmap(
    df.isnull(),
    cbar = False,
    cmap = 'viridis'
)
plt.title('missing values in the penguins dataset')
plt.xlabel('dataset columns')
plt.ylabel('penguins records')
plt.show()
print('\n dataset after removing complete empty rows:')
print(df.head())
categorical_columns = [
    'species',
    'island',
    'sex'
]
for column in categorical_columns:
    most_common_value = df[column].mode()[0]
    df[column].fillna(most_common_value)
numerical_columns = [
    'bill_length_mm',
    'bill_depth_mm',
    
    'flipper_length_mm',
    'body_mass_g'
]