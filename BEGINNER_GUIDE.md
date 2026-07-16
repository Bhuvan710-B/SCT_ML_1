# 🧭 Complete Beginner's Guide — SCT_ML_1

This guide assumes you have **never used Python, VS Code, or Git before**.
Follow every step in order. Don't skip anything.

---

## PART 1 — Installing Python

### Step 1: Download Python
1. Go to the official website: **https://www.python.org/downloads/**
2. Click the big yellow **"Download Python 3.x.x"** button (it auto-detects
   your operating system).

### Step 2: Install Python (Windows)
1. Open the downloaded `.exe` file.
2. **VERY IMPORTANT:** On the very first install screen, check the box at the
   bottom that says **"Add python.exe to PATH"**. If you skip this, your
   computer won't recognize the `python` command later.
3. Click **"Install Now"** and wait for it to finish.
4. Click **Close**.

### Step 3: Verify Python installed correctly
1. Open **Command Prompt** (press `Windows key`, type `cmd`, press Enter).
2. Type:
   ```
   python --version
   ```
3. Press Enter. You should see something like `Python 3.12.4`. If you see an
   error like "python is not recognized," Python was not added to PATH —
   reinstall it and make sure to check that box in Step 2.

---

## PART 2 — Installing VS Code

### Step 4: Download VS Code
1. Go to: **https://code.visualstudio.com/**
2. Click **"Download for Windows"** (or your OS).
3. Run the installer, accept the defaults, and click **Install**.

### Step 5: Install extensions
1. Open VS Code.
2. On the far-left sidebar, click the **Extensions icon** (it looks like 4
   squares, one detached).
3. Search for **"Python"** (published by Microsoft) → click **Install**.
4. Search for **"Jupyter"** (published by Microsoft) → click **Install**.

---

## PART 3 — Setting Up the Project Folder

### Step 6: Create your project folder
1. Create a new folder anywhere on your computer (e.g., Desktop), named:
   ```
   SCT_ML_1
   ```
2. Inside it, create a subfolder named `dataset`.

### Step 7: Open the folder in VS Code
1. Open VS Code.
2. Go to **File → Open Folder** and select your `SCT_ML_1` folder.

### Step 8: Open the terminal in VS Code
1. At the top menu bar, click **Terminal → New Terminal**.
2. A panel opens at the bottom of the screen — this is where you type
   commands. Everything below is typed here.

---

## PART 4 — Virtual Environment & Installing Packages

### Step 9: Why use a virtual environment?
A virtual environment is an isolated "bubble" for this project's Python
packages, so they don't conflict with other projects on your computer. It's
best practice, not strictly required, but strongly recommended.

Create it:
```
python -m venv venv
```
This creates a folder called `venv` inside your project.

### Step 10: Activate the virtual environment
**Windows:**
```
venv\Scripts\activate
```
**macOS/Linux:**
```
source venv/bin/activate
```
✅ You'll know it worked because your terminal line will now start with
`(venv)` before the folder path.

### Step 11: Install the required packages
```
pip install -r requirements.txt
```
This reads `requirements.txt` and installs pandas, numpy, matplotlib,
seaborn, and scikit-learn automatically. It usually takes **1–3 minutes**
depending on your internet speed. You'll see a lot of text scroll by — that's
normal. Wait until you see the terminal prompt return (no more scrolling
text) before typing anything else.

---

## PART 5 — Adding the Code and Data

### Step 12: Add `model.py`
Copy the provided `model.py` file into your `SCT_ML_1` project folder (same
level as `requirements.txt`, not inside `dataset`).

### Step 13: Add the dataset
1. Download `train.csv` and `test.csv` from the Kaggle House Prices
   competition page.
2. Place **both files** inside the `dataset/` folder, so the structure looks
   like:
   ```
   SCT_ML_1/
   ├── dataset/
   │   ├── train.csv
   │   └── test.csv
   ├── model.py
   ├── requirements.txt
   ...
   ```

---

## PART 6 — Running the Project

### Step 14: Run it
In the terminal (make sure `(venv)` is showing), type:
```
python model.py
```

### Step 15: What happens when you run it
- The script prints loading messages and the shape of your data.
- It cleans missing values.
- It creates 4 graphs and saves them into a new `screenshots/` folder.
- It trains the Linear Regression model.
- It prints **MAE, MSE, RMSE, and R² Score** — these numbers tell you how
  accurate the model is (lower error numbers = better; R² closer to 1 = better).
- It creates `output_predictions.csv` in your project folder.

This usually takes just a few seconds to run since Linear Regression is a
very lightweight model.

### Step 16: Open `output_predictions.csv`
Open it in Excel, Google Sheets, or VS Code. You'll see two columns:
- **Id** — matches each house in `test.csv`
- **SalePrice** — the model's predicted price for that house

### Step 17: How to confirm everything worked
✅ You should have:
- No red error text in the terminal
- 4 new `.png` files inside `screenshots/`
- A new `output_predictions.csv` file with numbers in it (not empty)
- Printed metrics (MAE, MSE, RMSE, R²) visible in the terminal

If all four of these are true, your project ran successfully! 🎉

---

## PART 7 — Uploading to GitHub

### Step 18: Create a GitHub account
Go to **https://github.com/** and sign up if you don't already have an account.

### Step 19: Install Git
1. Go to **https://git-scm.com/downloads**
2. Download and install Git for your OS (accept all default options).

### Step 20: Create a new repository on GitHub
1. On GitHub, click the **"+"** icon (top right) → **New repository**.
2. Name it `SCT_ML_1`.
3. Choose **Public** (so your internship mentor can view it).
4. Do NOT initialize with a README (you already have one) — leave all the
   checkboxes unchecked.
5. Click **Create repository**. Copy the repository URL shown
   (something like `https://github.com/your-username/SCT_ML_1.git`).

### Step 21: Push your project using Git commands
Open the terminal inside your project folder (VS Code terminal works fine)
and run these one at a time:

```
git init
```
→ Turns your folder into a Git repository (starts tracking changes).

```
git add .
```
→ Stages ALL files in the folder to be included in the next commit (a
"snapshot" of your project).

```
git commit -m "Initial Commit"
```
→ Saves that snapshot with a message describing what you did.

```
git branch -M main
```
→ Renames your default branch to `main` (GitHub's standard convention).

```
git remote add origin YOUR_REPOSITORY_LINK
```
→ Connects your local folder to the GitHub repository you created
(replace `YOUR_REPOSITORY_LINK` with the URL from Step 20).

```
git push -u origin main
```
→ Uploads all your committed files to GitHub. You may be asked to log in
through your browser the first time — follow the prompts.

### Step 22: Make sure the repository is public
1. Go to your repository on GitHub.
2. Click **Settings → General**.
3. Scroll to the **"Danger Zone"** — if it says "Change visibility" and it's
   currently private, click it and select **Public**.

---

## PART 8 — Screenshots to Take for Your Internship

Take and save these screenshots for your submission:
1. **Folder structure** — a screenshot of your project folder in VS Code's
   file explorer sidebar.
2. **Terminal output** — the full terminal after running `python model.py`,
   showing the printed MAE/MSE/RMSE/R² metrics.
3. **Graphs** — each of the 4 saved images in `screenshots/`
   (histogram, heatmap, and both scatter plots).
4. **GitHub repository page** — showing your uploaded files and green
   "Public" label.
5. **README.md rendered on GitHub** — GitHub automatically displays your
   README.md nicely on the repo's main page; screenshot that.
6. **`output_predictions.csv`** — opened in Excel/VS Code showing the Id
   and SalePrice columns with real numbers.

---

## PART 9 — Common Errors and Fixes

| Error | Cause | Fix |
|---|---|---|
| `'python' is not recognized as an internal or external command` | Python wasn't added to PATH | Reinstall Python and check "Add python.exe to PATH" |
| `ModuleNotFoundError: No module named 'pandas'` | Packages not installed, or venv not activated | Run `venv\Scripts\activate` then `pip install -r requirements.txt` |
| `FileNotFoundError: dataset/train.csv` | CSV files not placed correctly | Make sure `train.csv`/`test.csv` are inside the `dataset` folder |
| `git: command not found` | Git isn't installed | Install Git from git-scm.com and restart the terminal |
| `fatal: remote origin already exists` | You ran `git remote add origin` twice | Run `git remote remove origin` then add it again |
| Push asks for username/password and fails | GitHub no longer accepts plain passwords | Use the browser sign-in prompt, or set up a Personal Access Token |
| Graphs folder is empty | Script crashed before saving figures | Check the terminal for the actual Python error message above the crash |

---

## PART 10 — FAQ

**Q: Do I need to understand every line of code?**
A: No — read the comments, run it, and let understanding build over time.
That's normal for beginners.

**Q: What if my metrics (MAE, RMSE, R²) look different from the README example?**
A: That's expected — exact numbers vary depending on your data version and
the random train/validation split. As long as R² is reasonably positive
(e.g., above 0.6), your model is working correctly.

**Q: Can I use this same project structure for other Kaggle datasets?**
A: Yes! Just swap out the dataset and adjust the `features` list in
`model.py` to match the new dataset's column names.

**Q: Do I have to use a virtual environment?**
A: It's not mandatory, but strongly recommended. Without one, `pip install`
will install packages globally on your system, which can eventually cause
conflicts between different projects.

**Q: My internship only asked for Linear Regression — is this enough?**
A: Yes. This project uses exactly one Linear Regression model as required,
with proper data cleaning, evaluation metrics, and visualizations — a
complete Task 1 submission.

---

You now have everything you need — from installing Python for the very
first time, all the way to a working GitHub repository showing off your
project. Good luck with your internship! 🚀
