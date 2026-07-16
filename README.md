# 🏠 SCT_ML_1 — House Price Prediction using Linear Regression

## 📌 Project Title
**House Price Prediction using Linear Regression**
(SkillCraft Technology — Machine Learning Internship, Task 1)

## 🎯 Objective
The goal of this project is to build a simple, interpretable **Linear Regression**
model that predicts a house's sale price based on its square footage, number of
bedrooms, number of bathrooms, and a handful of other strong numeric predictors.
This project is designed as a beginner-friendly introduction to the end-to-end
Machine Learning workflow: loading data, cleaning it, visualizing it, training a
model, evaluating it, and generating final predictions.

## 📊 Dataset Description
This project uses the **Kaggle "House Prices - Advanced Regression Techniques"**
dataset, which contains detailed information about residential homes in Ames, Iowa.

| File | Description |
|---|---|
| `train.csv` | Training data — includes the true `SalePrice` for each house |
| `test.csv` | Test data — same features, but `SalePrice` is hidden (this is what we predict) |
| `sample_submission.csv` | Example of the expected submission format |
| `data_description.txt` | Full description of every column in the dataset |

**Features used in this project:**

| Feature | Meaning |
|---|---|
| `GrLivArea` | Above-ground living area (square feet) |
| `BedroomAbvGr` | Number of bedrooms above ground |
| `FullBath` | Number of full bathrooms |
| `HalfBath` | Number of half bathrooms |
| `TotalBsmtSF` | Total basement area (square feet) |
| `GarageArea` | Garage size (square feet) |
| `OverallQual` | Overall material & finish quality (1–10) |

**Target variable:** `SalePrice`

## 🛠️ Technologies Used
- **Python 3**
- **pandas** — data loading & manipulation
- **numpy** — numerical operations
- **matplotlib** — plotting
- **seaborn** — statistical visualizations
- **scikit-learn** — Linear Regression model & evaluation metrics

## ⚙️ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/SCT_ML_1.git
   cd SCT_ML_1
   ```
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```
3. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ How to Run
1. Download the Kaggle **House Prices** dataset and place `train.csv` and
   `test.csv` inside the `dataset/` folder.
2. Run the model script:
   ```bash
   python model.py
   ```
3. The script will:
   - Load and clean the data
   - Save 4 graphs into the `screenshots/` folder
   - Train the Linear Regression model
   - Print MAE, MSE, RMSE, and R² Score to the terminal
   - Save final predictions to `output_predictions.csv`

## 📁 Project Structure
```
SCT_ML_1/
│
├── dataset/
│   ├── train.csv
│   └── test.csv
│
├── screenshots/
│   ├── saleprice_histogram.png
│   ├── correlation_heatmap.png
│   ├── grlivarea_vs_saleprice.png
│   └── overallqual_vs_saleprice.png
│
├── model.py
├── requirements.txt
├── README.md
├── .gitignore
└── output_predictions.csv
```

## 🖼️ Screenshots
> Add your generated screenshots here after running the project.

- Distribution of Sale Prices — `screenshots/saleprice_histogram.png`
- Correlation Heatmap — `screenshots/correlation_heatmap.png`
- Living Area vs Sale Price — `screenshots/grlivarea_vs_saleprice.png`
- Overall Quality vs Sale Price — `screenshots/overallqual_vs_saleprice.png`

## 📈 Results
After training, the model prints validation metrics similar to:

```
Mean Absolute Error (MAE): ~20,000–25,000
Root Mean Squared Error (RMSE): ~35,000–45,000
R² Score: ~0.75–0.82
```

*(Exact numbers will vary slightly depending on the random train/validation split.)*
An R² around 0.75–0.85 means the model explains roughly 75–85% of the variation
in house prices using just 7 simple numeric features — a solid result for a
basic Linear Regression baseline.

## 🚀 Future Improvements
- Add more features (neighborhood, year built, lot size, etc.)
- Encode categorical variables (e.g., neighborhood, house style)
- Try more advanced models (Random Forest, Gradient Boosting, XGBoost)
- Perform feature scaling and outlier removal
- Use cross-validation instead of a single train/validation split
- Perform hyperparameter tuning with GridSearchCV

## ✅ Conclusion
This project demonstrates a complete, beginner-friendly Machine Learning pipeline:
from raw data to a trained model and real predictions. Linear Regression, while
simple, provides a strong and interpretable baseline for predicting house prices,
and this project structure can easily be extended with more advanced models later.

---
**Author:** *(Your Name Here)*
**Internship:** SkillCraft Technology — Machine Learning Track
