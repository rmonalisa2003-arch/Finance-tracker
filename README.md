# 💰 Simple Finance Tracker

A web-based finance tracker built with **Streamlit**.  
Upload your bank CSV statements, categorize your transactions, and visualize your spending with summary tables and pie charts.

## Features

- Upload transaction CSV files
- Automatic and manual expense categorization
- Add new categories dynamically
- View expense summary by category
- Interactive pie chart for expenses
- Supports multiple currencies (AED, INR, etc.)

## Installation

1. Clone the repository:
- git clone https://github.com/yourusername/finance-tracker.git

2. Navigate to the project folder:
- cd finance-tracker

3. Install dependencies:
- pip install -r requirements.txt

4. Run the app:
- streamlit run main.py

## Usage

1. Upload your bank transactions CSV file.

2. Add or edit categories for your expenses.

3. View summaries and charts for quick insights.

## Project Structure

Finance-Tracker/
│
├── main.py                  # Main Streamlit app file
├── categories.json          # JSON file to store custom categories
├── sample_transactions.csv  # Sample CSV file for testing
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── .gitignore               # Files/folders to ignore in Git

. main.py – Core Streamlit app that loads, categorizes, and displays transactions.

. categories.json – Stores your custom categories and keywords.

. sample_transactions.csv – Example CSV file for testing.

. requirements.txt – Lists Python packages needed to run the project.

. README.md – Documentation for the project.

--- .gitignore – Ensures unnecessary files (like temporary files,<img width="1366" height="768" alt="Screenshot (1)" src="https://github.com/user-attachments/assets/58109133-9863-44e6-97d2-ab2603486655" />
like __pycache__) aren’t committed

## Technologies Used

1. Python

2. Streamlit

3. Pandas

4. Plotly Express

## Future Improvements

1. Multi-currency support with automatic conversion.

2. Monthly/weekly trends and visualizations.

3. Export categorized transactions to CSV or Excel.
<img width="1366" height="768" alt="Screenshot (5)" src="https://github.com/user-attachments/assets/ddc45dd0-8436-45b5-9152-f0454e63c17f" />
<img width="1366" height="768" alt="Screenshot (4)" src="https://github.com/user-attachments/assets/90acd76d-4bae-40eb-ae99-83e02074cd72" />
<img width="1366" height="768" alt="Screenshot (3)" src="https://github.com/user-attachments/assets/920404fb-00c9-48ea-b354-6e46b70b6d0b" />
<img width="1366" height="768" alt="Screenshot (2)" src="https://github.com/user-attachments/assets/65446e90-a6eb-40f2-ade1-22a36fc9ad50" />
<img width="1366" height="768" alt="Screenshot (1)" src="https://github.com/user-attachments/assets/0eaa7d19-f1ff-41ed-9f5d-c62ca3d4284a" />
