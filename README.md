# Used Car Price Estimation Dashboard

A beginner-friendly Streamlit assignment project. It demonstrates:
- User signup and login
- SQLite database connectivity
- Secure password hashing (PBKDF2-HMAC-SHA256 with a unique salt)
- A dashboard with charts and filters
- A transparent, simulated used-car price estimate

## Important assignment note
This version does **not** train a machine-learning model. The estimator uses a simple
rule-based formula only to demonstrate the interface. Its output is educational and
must not be treated as a real market valuation.

## Requirements
- Python 3.10 or newer
- pip

## Setup on Windows

1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open Terminal in VS Code.
4. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\Scripts\activate
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Run the application:

   ```bash
   streamlit run app.py
   ```

8. The app will open in your browser. Use **Sign Up** to create an account, then log in.

## Project structure

```text
used_car_price_dashboard/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── used_cars.csv
```

The SQLite database (`users.db`) is created automatically when the app starts.
It is excluded from GitHub by `.gitignore`.

## Dataset
`data/used_cars.csv` is a small illustrative sample dataset created for demonstrating
the dashboard. For the final course project, replace it with a relevant public dataset
from Kaggle, Hugging Face or UCI, and cite the original dataset source.

## GitHub upload checklist
- Upload source code, CSV dataset, requirements.txt and README.md.
- Do not upload `users.db`, passwords, API keys, `.env`, or the virtual environment.
- Make the repository public if required by your instructor.
