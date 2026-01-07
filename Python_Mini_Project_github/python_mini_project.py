#IMPORT LIBRARIES
import pandas as pd

df = pd.read_csv('/content/python_project.csv')

print("First 5 rows of the DataFrame:")
print(df.head())

print("\nConcise summary of the DataFrame (data types and non-null values):")
df.info()

print("\nDescriptive statistics of numerical columns:")
print(df.describe())

print("\nNumber of missing values for each column:")
print(df.isnull().sum())

import numpy as np

# 1. Replace all negative values in 'family_income' with NaN
df['family_income'] = df['family_income'].apply(lambda x: np.nan if x < 0 else x)

# 2. Standardize 'gender' column
df['gender'] = df['gender'].replace({'M': 'Male', 'F': 'Female', 'FEMALE': 'Female', 'MALE': 'Male'})

# 3. Standardize 'scholarship', 'extra_curricular', and 'sports_participation' columns
def standardize_yn(series):
    return series.replace({'Y': 'Yes', 'y': 'Yes', 'N': 'No', 'n': 'No'})

df['scholarship'] = standardize_yn(df['scholarship'])
df['extra_curricular'] = standardize_yn(df['extra_curricular'])
df['sports_participation'] = standardize_yn(df['sports_participation'])

# Identify numerical and categorical columns for imputation
numerical_cols_to_impute = ['age', 'cgpa', 'attendance_rate', 'past_failures', 'study_hours_per_week', 'family_income']
categorical_cols_to_impute_mode = ['gender', 'department', 'scholarship', 'extra_curricular', 'sports_participation']

# 4. Impute missing values in numerical columns with their respective medians
for col in numerical_cols_to_impute:
    if df[col].isnull().any():
        median_val = df[col].median()
        df[col].fillna(median_val, inplace=True)

# 5. Impute missing values in categorical columns with their respective modes
for col in categorical_cols_to_impute_mode:
    if df[col].isnull().any():
        mode_val = df[col].mode()[0]
        df[col].fillna(mode_val, inplace=True)

# 6. Impute missing values in 'parental_education' with 'Unknown'
df['parental_education'].fillna('Unknown', inplace=True)

# 7. Drop the 'student_id' column
df.drop('student_id', axis=1, inplace=True)

print("DataFrame after cleaning and preprocessing:")
print(df.head())
print("\nNumber of missing values after cleaning:")
print(df.isnull().sum())

import numpy as np

# 1. Replace all negative values in 'family_income' with NaN
df['family_income'] = df['family_income'].apply(lambda x: np.nan if x < 0 else x)

# 2. Standardize 'gender' column
df['gender'] = df['gender'].replace({'M': 'Male', 'F': 'Female', 'FEMALE': 'Female', 'MALE': 'Male'})

# 3. Standardize 'scholarship', 'extra_curricular', and 'sports_participation' columns
def standardize_yn(series):
    return series.replace({'Y': 'Yes', 'y': 'Yes', 'N': 'No', 'n': 'No'})

df['scholarship'] = standardize_yn(df['scholarship'])
df['extra_curricular'] = standardize_yn(df['extra_curricular'])
df['sports_participation'] = standardize_yn(df['sports_participation'])

# Identify numerical and categorical columns for imputation
numerical_cols_to_impute = ['age', 'cgpa', 'attendance_rate', 'past_failures', 'study_hours_per_week', 'family_income']
categorical_cols_to_impute_mode = ['gender', 'department', 'scholarship', 'extra_curricular', 'sports_participation']

# 4. Impute missing values in numerical columns with their respective medians
for col in numerical_cols_to_impute:
    if df[col].isnull().any():
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

# 5. Impute missing values in categorical columns with their respective modes
for col in categorical_cols_to_impute_mode:
    if df[col].isnull().any():
        mode_val = df[col].mode()[0]
        df[col] = df[col].fillna(mode_val)

# 6. Impute missing values in 'parental_education' with 'Unknown'
df['parental_education'] = df['parental_education'].fillna('Unknown')

# 7. Drop the 'student_id' column
df.drop('student_id', axis=1, inplace=True)

print("DataFrame after cleaning and preprocessing:")
print(df.head())
print("\nNumber of missing values after cleaning:")
print(df.isnull().sum())

import numpy as np

# 1. Replace all negative values in 'family_income' with NaN
df['family_income'] = df['family_income'].apply(lambda x: np.nan if x < 0 else x)

# 2. Standardize 'gender' column
df['gender'] = df['gender'].replace({'M': 'Male', 'F': 'Female', 'FEMALE': 'Female', 'MALE': 'Male'})

# 3. Standardize 'scholarship', 'extra_curricular', and 'sports_participation' columns
def standardize_yn(series):
    return series.replace({'Y': 'Yes', 'y': 'Yes', 'N': 'No', 'n': 'No'})

df['scholarship'] = standardize_yn(df['scholarship'])
df['extra_curricular'] = standardize_yn(df['extra_curricular'])
df['sports_participation'] = standardize_yn(df['sports_participation'])

# Identify numerical and categorical columns for imputation
numerical_cols_to_impute = ['age', 'cgpa', 'attendance_rate', 'past_failures', 'study_hours_per_week', 'family_income']
categorical_cols_to_impute_mode = ['gender', 'department', 'scholarship', 'extra_curricular', 'sports_participation']

# 4. Impute missing values in numerical columns with their respective medians
for col in numerical_cols_to_impute:
    if df[col].isnull().any():
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

# 5. Impute missing values in categorical columns with their respective modes
for col in categorical_cols_to_impute_mode:
    if df[col].isnull().any():
        mode_val = df[col].mode()[0]
        df[col] = df[col].fillna(mode_val)

# 6. Impute missing values in 'parental_education' with 'Unknown'
df['parental_education'] = df['parental_education'].fillna('Unknown')

# 7. Drop the 'student_id' column if it exists
if 'student_id' in df.columns:
    df.drop('student_id', axis=1, inplace=True)

print("DataFrame after cleaning and preprocessing:")
print(df.head())
print("\nNumber of missing values after cleaning:")
print(df.isnull().sum())

print("Descriptive statistics for numerical columns:")
print(df.describe())

print("\nValue counts for categorical columns:")
for col in df.select_dtypes(include='object').columns:
    print(f"\nValue counts for '{col}':")
    print(df[col].value_counts())

print("\nCorrelation Matrix for Numerical Columns:")
numerical_df = df.select_dtypes(include=['number'])
correlation_matrix = numerical_df.corr()
print(correlation_matrix)

print("\nCorrelations with 'dropout' target variable:")
print(correlation_matrix['dropout'].sort_values(ascending=False))

numerical_cols = ['age', 'cgpa', 'attendance_rate', 'family_income', 'past_failures', 'study_hours_per_week', 'assignments_submitted', 'projects_completed', 'total_activities']

plt.figure(figsize=(15, 10))
for i, col in enumerate(numerical_cols):
    plt.subplot(3, 3, i + 1) # Adjust subplot grid based on number of columns
    sns.histplot(df[col], kde=True)
    plt.title(f'Distribution of {col}')
    plt.xlabel(col)
    plt.ylabel('Frequency')
plt.tight_layout()
plt.show()
print("Histograms for numerical columns displayed.")

categorical_cols = ['gender', 'department', 'scholarship', 'parental_education', 'extra_curricular', 'sports_participation']

plt.figure(figsize=(16, 12))
for i, col in enumerate(categorical_cols):
    plt.subplot(2, 3, i + 1) # Adjust subplot grid based on number of columns
    sns.countplot(data=df, x=col, hue='dropout', palette='viridis')
    plt.title(f'Distribution of {col} by Dropout Status')
    plt.xlabel(col)
    plt.ylabel('Count')
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Dropout', labels=['No', 'Yes'])
plt.tight_layout()
plt.show()
print("Count plots for categorical columns by dropout status displayed.")

key_numerical_features = ['cgpa', 'attendance_rate', 'past_failures']

plt.figure(figsize=(15, 5))
for i, col in enumerate(key_numerical_features):
    plt.subplot(1, 3, i + 1) # Adjust subplot grid based on number of columns
    sns.boxplot(data=df, x='dropout', y=col, palette='plasma')
    plt.title(f'{col} vs. Dropout Status')
    plt.xlabel('Dropout (0=No, 1=Yes)')
    plt.ylabel(col)
plt.tight_layout()
plt.show()
print("Box plots showing relationship between key numerical features and dropout status displayed.")

key_numerical_features = ['cgpa', 'attendance_rate', 'past_failures']

plt.figure(figsize=(15, 5))
for i, col in enumerate(key_numerical_features):
    plt.subplot(1, 3, i + 1) # Adjust subplot grid based on number of columns
    sns.boxplot(data=df, x='dropout', y=col, hue='dropout', palette='plasma', legend=False)
    plt.title(f'{col} vs. Dropout Status')
    plt.xlabel('Dropout (0=No, 1=Yes)')
    plt.ylabel(col)
plt.tight_layout()
plt.show()
print("Box plots showing relationship between key numerical features and dropout status displayed.")

categorical_cols = ['gender', 'department', 'scholarship', 'parental_education', 'extra_curricular', 'sports_participation']

plt.figure(figsize=(18, 15))
for i, col in enumerate(categorical_cols):
    plt.subplot(3, 2, i + 1) # Adjust subplot grid based on number of columns
    # Calculate proportions for stacked bar chart
    dropout_proportions = df.groupby(col)['dropout'].value_counts(normalize=True).unstack()
    dropout_proportions.plot(kind='bar', stacked=True, ax=plt.gca(), cmap='viridis')
    plt.title(f'Dropout Proportion by {col}')
    plt.xlabel(col)
    plt.ylabel('Proportion')
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Dropout', labels=['No', 'Yes'])
plt.tight_layout()
plt.show()
print("Stacked bar charts showing relationship between key categorical features and dropout status displayed.")

plt.figure(figsize=(18, 6))

# Histogram for family_income
plt.subplot(1, 3, 1)
sns.histplot(df['family_income'], kde=True, bins=50)
plt.title('Distribution of Family Income')
plt.xlabel('Family Income')
plt.ylabel('Frequency')

# Box plot for family_income to identify outliers
plt.subplot(1, 3, 2)
sns.boxplot(y=df['family_income'], palette='viridis')
plt.title('Box Plot of Family Income (Outliers)')
plt.ylabel('Family Income')

# Box plot for family_income vs. dropout
plt.subplot(1, 3, 3)
sns.boxplot(data=df, x='dropout', y='family_income', hue='dropout', palette='plasma', legend=False)
plt.title('Family Income vs. Dropout Status')
plt.xlabel('Dropout (0=No, 1=Yes)')
plt.ylabel('Family Income')

plt.tight_layout()
plt.show()
print("Histograms and box plots for family_income displayed, including its relationship with dropout.")

plt.figure(figsize=(18, 6))

# Histogram for family_income
plt.subplot(1, 3, 1)
sns.histplot(df['family_income'], kde=True, bins=50)
plt.title('Distribution of Family Income')
plt.xlabel('Family Income')
plt.ylabel('Frequency')

# Box plot for family_income to identify outliers
plt.subplot(1, 3, 2)
sns.boxplot(y=df['family_income'])
plt.title('Box Plot of Family Income (Outliers)')
plt.ylabel('Family Income')

# Box plot for family_income vs. dropout
plt.subplot(1, 3, 3)
sns.boxplot(data=df, x='dropout', y='family_income', hue='dropout', palette='plasma', legend=False)
plt.title('Family Income vs. Dropout Status')
plt.xlabel('Dropout (0=No, 1=Yes)')
plt.ylabel('Family Income')

plt.tight_layout()
plt.show()
print("Histograms and box plots for family_income displayed, including its relationship with dropout.")

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
sns.countplot(data=df, x='scholarship', hue='dropout', palette='viridis')
plt.title('Value Counts of Scholarship by Dropout Status')
plt.xlabel('Scholarship')
plt.ylabel('Count')
plt.legend(title='Dropout', labels=['No', 'Yes'])

plt.subplot(1, 2, 2)
sns.countplot(data=df, x='extra_curricular', hue='dropout', palette='viridis')
plt.title('Value Counts of Extra-curricular by Dropout Status')
plt.xlabel('Extra-curricular')
plt.ylabel('Count')
plt.legend(title='Dropout', labels=['No', 'Yes'])

plt.tight_layout()
plt.show()

print("Value counts for 'scholarship':")
print(df['scholarship'].value_counts())

print("\nValue counts for 'extra_curricular':")
print(df['extra_curricular'].value_counts())

df['scholarship'] = df['scholarship'].replace('Nope', 'No')
df['extra_curricular'] = df['extra_curricular'].replace('-', 'No')

print("Value counts for 'scholarship' after standardization:")
print(df['scholarship'].value_counts())

print("\nValue counts for 'extra_curricular' after standardization:")
print(df['extra_curricular'].value_counts())

import pandas as pd

# Identify categorical columns (excluding 'dropout' target variable)
categorical_cols_for_encoding = df.select_dtypes(include='object').columns.tolist()

# Apply one-hot encoding
df_encoded = pd.get_dummies(df, columns=categorical_cols_for_encoding, drop_first=True)

# Separate features (X) and target variable (y)
X = df_encoded.drop('dropout', axis=1)
y = df_encoded['dropout']

print("Shape of X (features):", X.shape)
print("Shape of y (target):", y.shape)
print("First 5 rows of X:")
print(X.head())
print("First 5 rows of y:")
print(y.head())

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 1. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. Instantiate a Logistic Regression model
model = LogisticRegression(random_state=42, max_iter=1000)

# 3. Train the model
model.fit(X_train, y_train)

print("Logistic Regression model trained successfully.")
print(f"Training data shape: {X_train.shape}, {y_train.shape}")
print(f"Testing data shape: {X_test.shape}, {y_test.shape}")

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 1. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. Instantiate a Logistic Regression model
# Increased max_iter and specified solver to address ConvergenceWarning
model = LogisticRegression(random_state=42, max_iter=5000, solver='liblinear')

# 3. Train the model
model.fit(X_train, y_train)

print("Logistic Regression model trained successfully.")
print(f"Training data shape: {X_train.shape}, {y_train.shape}")
print(f"Testing data shape: {X_test.shape}, {y_test.shape}")

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 1. Make predictions on the test data
y_pred = model.predict(X_test)

# 2. Calculate and print classification metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nModel Performance Metrics:")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1-Score: {f1:.4f}")

# 3. Generate and display the confusion matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['Predicted No Dropout', 'Predicted Dropout'],
            yticklabels=['Actual No Dropout', 'Actual Dropout'])
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.show()

# 4. Extract and display feature coefficients (importances)
if hasattr(model, 'coef_'):
    feature_coefficients = pd.Series(model.coef_[0], index=X.columns)
    print("\nFeature Coefficients (Model Importances) - Top 10 Positive:")
    print(feature_coefficients.nlargest(10))
    print("\nFeature Coefficients (Model Importances) - Top 10 Negative:")
    print(feature_coefficients.nsmallest(10))
else:
    print("\nModel does not have 'coef_' attribute. Cannot display feature importances.")

    from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 1. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. Instantiate a Logistic Regression model
# Increased max_iter and specified solver to address ConvergenceWarning
# Added class_weight='balanced' to handle class imbalance
model = LogisticRegression(random_state=42, max_iter=5000, solver='liblinear', class_weight='balanced')

# 3. Train the model
model.fit(X_train, y_train)

print("Logistic Regression model trained successfully.")
print(f"Training data shape: {X_train.shape}, {y_train.shape}")
print(f"Testing data shape: {X_test.shape}, {y_test.shape}")

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 1. Make predictions on the test data
y_pred = model.predict(X_test)

# 2. Calculate and print classification metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nModel Performance Metrics:")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1-Score: {f1:.4f}")

# 3. Generate and display the confusion matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['Predicted No Dropout', 'Predicted Dropout'],
            yticklabels=['Actual No Dropout', 'Actual Dropout'])
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.show()

# 4. Extract and display feature coefficients (importances)
if hasattr(model, 'coef_'):
    feature_coefficients = pd.Series(model.coef_[0], index=X.columns)
    print("\nFeature Coefficients (Model Importances) - Top 10 Positive:")
    print(feature_coefficients.nlargest(10))
    print("\nFeature Coefficients (Model Importances) - Top 10 Negative:")
    print(feature_coefficients.nsmallest(10))
else:
    print("\nModel does not have 'coef_' attribute. Cannot display feature importances.")

    # STEP 1: IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# STEP 2: DATA LOADING & INSPECTION

df = pd.read_csv(
    "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
)

# View first 5 rows
df.head()

# Dataset shape
df.shape

# Dataset information
df.info()

# STEP 3: DATA CLEANING & PREPROCESSING

# Check missing values
df.isnull().sum()

# Check duplicate rows
df.duplicated().sum()

# Remove duplicates
df = df.drop_duplicates()

# Updated shape
df.shape

# STEP 4: EXPLORATORY DATA ANALYSIS

# Statistical summary
df.describe()

# Separate numerical and categorical columns
numerical_cols = df.select_dtypes(include=np.number).columns
categorical_cols = df.select_dtypes(include='object').columns

numerical_cols, categorical_cols

# STEP 5: DATA VISUALIZATION

# Histogram
df[numerical_cols].hist(figsize=(10,6))
plt.suptitle("Distribution of Numerical Features")
plt.show()

# Scatter plot
plt.figure(figsize=(6,4))
sns.scatterplot(
    x='sepal_length',
    y='sepal_width',
    hue='species',
    data=df
)
plt.title("Sepal Length vs Sepal Width")
plt.show()

# Box plot
plt.figure(figsize=(6,4))
sns.boxplot(
    x='species',
    y='petal_length',
    data=df
)
plt.title("Petal Length Distribution by Species")
plt.show()

# Pair plot
sns.pairplot(df, hue='species')
plt.show()

# Heatmap (numerical columns only)
plt.figure(figsize=(6,4))
sns.heatmap(
    df.select_dtypes(include='number').corr(),
    annot=True,
    cmap='coolwarm'
)
plt.title("Correlation Heatmap (Iris Dataset)")
plt.show()

# STEP 6: PREDICTIVE MODELING

X = df.drop("species", axis=1)
y = df["species"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Logistic Regression model
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# STEP 7: MODEL EVALUATION

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
print("Confusion Matrix:\n")
print(confusion_matrix(y_test, y_pred))