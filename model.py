"""
=====================================================================
 SCT_ML_1 - House Price Prediction using Linear Regression
=====================================================================
Project   : SkillCraft Technology Internship - Task 1
Author    : (Your Name Here)
Goal      : Predict house sale prices using square footage, bedrooms,
            bathrooms, and a few other numeric features, using a
            simple Linear Regression model.

WHO IS THIS FOR?
This file is written for someone who has NEVER written a Machine
Learning program before. Every single block of code has a comment
above it explaining:
    1) WHAT the line/block does
    2) WHY we need it
    3) WHAT the output/result means

You do not need to understand everything the first time you read it.
Just run it, watch what happens, then come back and re-read the
comments - it will make much more sense once you've seen the output.
=====================================================================
"""

# ---------------------------------------------------------------
# STEP 0: IMPORT LIBRARIES
# ---------------------------------------------------------------
# In Python, a "library" (or "package") is a bundle of pre-written
# code that someone else created so we don't have to write
# everything from scratch. We "import" them to use their tools.

import pandas as pd
# pandas -> lets us load and work with tables of data (like Excel,
# but in code). We use "pd" as a short nickname so we don't have to
# type "pandas" every time.

import numpy as np
# numpy -> lets us do fast math on lists/arrays of numbers.

import matplotlib.pyplot as plt
# matplotlib -> lets us draw graphs and charts.

import seaborn as sns
# seaborn -> sits on top of matplotlib and makes prettier graphs
# with less code (great for heatmaps).

import os
# os -> lets Python talk to your computer's folders/files
# (e.g. creating the "screenshots" folder if it doesn't exist).

from sklearn.model_selection import train_test_split
# This function splits our data into two parts:
#   - a TRAINING set (the model learns from this)
#   - a VALIDATION set (we test the model on this to see how good it is,
#     using data it has NOT seen before)

from sklearn.linear_model import LinearRegression
# This is the actual Machine Learning model we are going to use.
# Linear Regression tries to draw the "best straight-line
# relationship" between the input features (like square footage)
# and the target (SalePrice).

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
# These are "scoring" tools. After the model makes predictions, we
# use these to measure how good/bad the predictions were.


# ---------------------------------------------------------------
# STEP 1: CREATE THE SCREENSHOTS FOLDER (IF IT DOESN'T EXIST)
# ---------------------------------------------------------------
# We will save all our graphs into a folder called "screenshots".
# os.makedirs(..., exist_ok=True) creates the folder, but if it
# already exists, it will NOT throw an error (exist_ok=True means
# "it's okay if it already exists").
os.makedirs("screenshots", exist_ok=True)


# ---------------------------------------------------------------
# STEP 2: LOAD THE DATASET
# ---------------------------------------------------------------
# pd.read_csv() opens a .csv file and turns it into a "DataFrame"
# (basically a table with rows and columns, like a spreadsheet).
#
# We assume train.csv and test.csv are placed inside a folder
# called "dataset" next to this model.py file.
print("Loading datasets...")

train_df = pd.read_csv("dataset/train.csv")
test_df = pd.read_csv("dataset/test.csv")

# .shape tells us (number_of_rows, number_of_columns)
print(f"Train data shape: {train_df.shape}")
print(f"Test data shape: {test_df.shape}")
# WHY THIS MATTERS: If this prints (1460, 81) for train, it means
# the training file loaded correctly with 1460 houses and 81 columns
# of information about each house.


# ---------------------------------------------------------------
# STEP 3: SELECT THE FEATURES WE WILL USE
# ---------------------------------------------------------------
# "Features" = the input columns the model will learn from.
# We are told to focus on square footage, bedrooms, and bathrooms,
# plus a few other strong numeric predictors of price.
#
# GrLivArea    -> Above ground living area in square feet (this is
#                 our main "square footage" feature)
# BedroomAbvGr -> Number of bedrooms above ground
# FullBath     -> Number of full bathrooms
# HalfBath     -> Number of half bathrooms
# TotalBsmtSF  -> Total basement square feet (extra square footage)
# GarageArea   -> Garage size in square feet
# OverallQual  -> Overall material/finish quality (1-10 rating,
#                 very strongly correlated with price)
features = [
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "HalfBath",
    "TotalBsmtSF",
    "GarageArea",
    "OverallQual",
]

target = "SalePrice"
# This is the column we are trying to PREDICT. It only exists in
# train.csv, because test.csv is the "unseen" data we generate
# predictions for.


# ---------------------------------------------------------------
# STEP 4: HANDLE MISSING VALUES (DATA CLEANING)
# ---------------------------------------------------------------
# Real-world data is messy. Some houses might be missing a value for
# "GarageArea" (maybe there's no garage) or "TotalBsmtSF" (no
# basement). If we don't fix these missing values, the model will
# CRASH when it tries to do math with an empty cell.
#
# STRATEGY: For every numeric feature column, if a value is missing,
# replace it with the MEDIAN of that column. The median is the
# "middle value" if you sorted the column - it's a safe, simple
# choice that isn't thrown off by extreme outliers (unlike the mean).
#
# We do this safely: we first check the column actually EXISTS in
# the dataframe before touching it, so the script never crashes even
# if a column name is missing/different.

def clean_missing_values(df, columns):
    """
    Loops through each column name in `columns`.
    If the column exists in `df`, fills any missing (NaN) values
    with that column's median value.
    Returns the cleaned dataframe.
    """
    for col in columns:
        if col in df.columns:
            median_value = df[col].median()
            # .fillna(value) replaces all empty/missing cells with
            # the given value. inplace=True means "change the
            # dataframe directly" instead of returning a new copy.
            df[col] = df[col].fillna(median_value)
        else:
            # If a column is missing entirely, we print a warning
            # instead of crashing, so you know something's off.
            print(f"Warning: column '{col}' not found in dataframe.")
    return df


print("Cleaning missing values...")
train_df = clean_missing_values(train_df, features + [target])
test_df = clean_missing_values(test_df, features)


# ---------------------------------------------------------------
# STEP 5: EXPLORATORY DATA VISUALIZATIONS
# ---------------------------------------------------------------
# Before training a model, it's good practice to LOOK at the data.
# This helps us understand patterns and check our assumptions.
# We save every graph as a .png image inside the screenshots folder.

print("Creating visualizations...")

# --- Graph 1: Histogram of SalePrice ---
# A histogram shows how the sale prices are distributed (are most
# houses cheap? expensive? is there a "normal" price range?).
plt.figure(figsize=(8, 5))
sns.histplot(train_df[target], bins=40, kde=True)
plt.title("Distribution of House Sale Prices")
plt.xlabel("Sale Price ($)")
plt.ylabel("Number of Houses")
plt.tight_layout()
plt.savefig("screenshots/saleprice_histogram.png")
plt.close()  # closes the figure so it doesn't overlap with the next one

# --- Graph 2: Correlation Heatmap ---
# Correlation tells us how strongly two numbers move together.
# A heatmap colors each pair of features based on this relationship
# so we can visually spot which features matter most for SalePrice.
plt.figure(figsize=(8, 6))
correlation_data = train_df[features + [target]].corr()
sns.heatmap(correlation_data, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap of Selected Features")
plt.tight_layout()
plt.savefig("screenshots/correlation_heatmap.png")
plt.close()

# --- Graph 3: GrLivArea vs SalePrice scatter plot ---
# A scatter plot shows each house as a single dot. If bigger houses
# (higher GrLivArea) tend to cost more, we should see the dots
# trending upward from left to right.
plt.figure(figsize=(8, 5))
sns.scatterplot(x=train_df["GrLivArea"], y=train_df[target])
plt.title("Living Area vs Sale Price")
plt.xlabel("Above Ground Living Area (sq ft)")
plt.ylabel("Sale Price ($)")
plt.tight_layout()
plt.savefig("screenshots/grlivarea_vs_saleprice.png")
plt.close()

# --- Graph 4: OverallQual vs SalePrice scatter plot ---
plt.figure(figsize=(8, 5))
sns.scatterplot(x=train_df["OverallQual"], y=train_df[target])
plt.title("Overall Quality vs Sale Price")
plt.xlabel("Overall Quality (1 = Poor, 10 = Excellent)")
plt.ylabel("Sale Price ($)")
plt.tight_layout()
plt.savefig("screenshots/overallqual_vs_saleprice.png")
plt.close()

print("Graphs saved inside the 'screenshots' folder.")


# ---------------------------------------------------------------
# STEP 6: PREPARE DATA FOR THE MODEL (X and y)
# ---------------------------------------------------------------
# By ML convention:
#   X = the input features (what the model learns FROM)
#   y = the target (what the model tries to PREDICT)
X = train_df[features]
y = train_df[target]


# ---------------------------------------------------------------
# STEP 7: SPLIT INTO TRAINING AND VALIDATION SETS
# ---------------------------------------------------------------
# We do NOT train the model on 100% of our data. Instead, we hide
# a portion of it (here, 20%) so we can test the model on data it
# has never seen. This tells us how well it might perform on
# brand-new houses in the real world.
#
# test_size=0.2      -> 20% of the data goes into the validation set
# random_state=42    -> makes the split reproducible (same split
#                       every time you run the code, so results
#                       don't randomly change between runs)
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training samples: {X_train.shape[0]}")
print(f"Validation samples: {X_val.shape[0]}")


# ---------------------------------------------------------------
# STEP 8: CREATE AND TRAIN THE LINEAR REGRESSION MODEL
# ---------------------------------------------------------------
# LinearRegression() creates an empty/untrained model object.
model = LinearRegression()

# .fit(X_train, y_train) is where the actual "learning" happens.
# The model looks at the training features (X_train) and the
# matching correct answers (y_train), and figures out the best
# weight (importance) to give each feature so that:
#   predicted_price ≈ w1*GrLivArea + w2*BedroomAbvGr + ... + bias
print("Training the Linear Regression model...")
model.fit(X_train, y_train)
print("Model training complete!")


# ---------------------------------------------------------------
# STEP 9: EVALUATE THE MODEL ON THE VALIDATION SET
# ---------------------------------------------------------------
# Now we ask the trained model to predict prices for the
# validation houses (which it has never seen), and compare its
# guesses to the REAL prices to see how accurate it is.
val_predictions = model.predict(X_val)

# Mean Absolute Error (MAE):
#   Average of |real_price - predicted_price| across all houses.
#   Easy to interpret: "on average, we are off by $X."
mae = mean_absolute_error(y_val, val_predictions)

# Mean Squared Error (MSE):
#   Similar to MAE, but squares each error before averaging.
#   This punishes big mistakes more heavily than small ones.
mse = mean_squared_error(y_val, val_predictions)

# Root Mean Squared Error (RMSE):
#   Just the square root of MSE. Brings the error back into the
#   same unit as the target (dollars), which makes it easier to
#   interpret than raw MSE.
rmse = np.sqrt(mse)

# R² Score (Coefficient of Determination):
#   Tells us what % of the variation in house prices our model
#   is able to explain, on a scale from roughly 0 to 1
#   (1.0 = perfect predictions, 0.0 = no better than guessing the
#   average price every time). Can occasionally be negative if the
#   model performs worse than a flat average guess.
r2 = r2_score(y_val, val_predictions)

print("\n--- Model Performance on Validation Data ---")
print(f"Mean Absolute Error (MAE): {mae:,.2f}")
print(f"Mean Squared Error (MSE): {mse:,.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:,.2f}")
print(f"R² Score: {r2:.4f}")


# ---------------------------------------------------------------
# STEP 10: PREDICT ON THE REAL TEST SET AND SAVE RESULTS
# ---------------------------------------------------------------
# test.csv has no SalePrice column - that's what we need to predict
# and submit. We feed the same feature columns into our trained
# model to generate final predictions.
X_test = test_df[features]
test_predictions = model.predict(X_test)

# Build the final submission dataframe with just the two columns
# required: Id and SalePrice.
submission = pd.DataFrame({
    "Id": test_df["Id"],
    "SalePrice": test_predictions
})

# Save it as a .csv file. index=False means "don't add an extra
# unnamed column of row numbers" - Kaggle-style submissions never
# want that extra column.
submission.to_csv("output_predictions.csv", index=False)

print("\nPredictions saved to 'output_predictions.csv'")
print("Project complete! Check the screenshots folder for graphs, "
      "and output_predictions.csv for your final predictions.")
