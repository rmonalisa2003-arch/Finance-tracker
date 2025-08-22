import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

# Page settings
st.set_page_config(page_title="Simple Finance Tracker", page_icon="💰", layout="wide")

category_file = "categories.json"

if "categories" not in st.session_state:
    st.session_state.categories = {"Uncategorized": []}

if os.path.exists(category_file):
    with open(category_file, "r") as f:
        st.session_state.categories = json.load(f)

def save_categories():
    with open(category_file, "w") as f:
        json.dump(st.session_state.categories, f)

def categorize_transaction(df):        
    df["Category"] = "Uncategorized"

    for category, keywords in st.session_state.categories.items():
        if category == "Uncategorized" or not keywords:
            continue

        # Convert keywords to lowercase and strip whitespace
        lowered_keywords = [keyword.lower().strip() for keyword in keywords]

        for idx, row in df.iterrows():
            details = row["Details"].lower().strip()
            if any(keyword in details for keyword in lowered_keywords):
                df.at[idx, "Category"] = category
    return df

# Function to load CSV
def load_transactions(file):
    try:
        df = pd.read_csv(file)
        df.columns = [col.strip() for col in df.columns]  # Clean column names
        df["Amount"] = df["Amount"].astype(str).str.replace(",", "").astype(float)  # Ensure Amount is float
        df["Date"] = pd.to_datetime(df["Date"], format="%d %b %Y", errors="coerce")  # Convert Date to datetime
        return df
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        return None

def add_category_keyword(category, keyword):
    keyword = keyword.strip()
    if keyword and keyword not in st.session_state.categories.get(category, []):
        st.session_state.categories[category].append(keyword)
        save_categories()
        return True
    
    return False

# Main app
def main():
    

    st.title("💰 Simple Finance Tracker")

    uploaded_file = st.file_uploader("Upload your transactions CSV file", type=["csv"])

    if uploaded_file is not None:
        df = load_transactions(uploaded_file)

        if df is not None:  
            debits_df = df[df["Debit/Credit"].str.strip().str.lower() == "debit"].copy()
            credits_df = df[df["Debit/Credit"].str.strip().str.lower() == "credit"].copy()
            # Change currency
            debits_df["Currency"] = "INR"
            credits_df["Currency"] = "INR"

            st.session_state.debits_df = debits_df

            # Tabs for Debits and Credits
            tab1, tab2 = st.tabs(["Expenses (Debits)", "Payments (Credits)"])

            with tab1:
               
                # Add new category
                new_category = st.text_input("New Category Name")
                add_button = st.button("Add Category")

                if add_button and new_category:
                    if new_category and new_category not in st.session_state.categories:
                        st.session_state.categories[new_category] = []
                        save_categories()
                        st.rerun()

                
                # Show expenses table
                st.subheader("Your Expenses")
                if not st.session_state.debits_df.empty:
                    st.session_state.debits_df = categorize_transaction(st.session_state.debits_df)
                edited_df = st.data_editor(
                    st.session_state.debits_df[["Date", "Details", "Amount", "Category"]],
                    column_config={
                        "Date"  : st.column_config.DateColumn("Date", format="DD/MMM/YYYY"),
                        "Amount": st.column_config.NumberColumn("Amount", format="₹%.2f"
),
                        "Category": st.column_config.SelectboxColumn(
                            "Category",
                            options=list(st.session_state.categories.keys())
                        )
                    },
                    hide_index=True,
                    use_container_width=True,
                    key="category_editor"
                )

                save_button = st.button("Apply changes" , type="primary")
                if save_button:
                    for idx, row in edited_df.iterrows():
                        original_details = st.session_state.debits_df.at[idx, "Details"]
                        new_category = row["Category"]
                        if new_category != "Uncategorized":
                            if add_category_keyword(new_category, original_details):
                                st.success(f'Added "{original_details}" to category "{new_category}"')

                st.subheader("Expenses Summary")
                category_totals = st.session_state.debits_df.groupby("Category")["Amount"].sum().reset_index()
                category_totals = category_totals.sort_values(by="Amount", ascending=False)

                st.dataframe(category_totals, 
                             column_config={
                                 "Category": st.column_config.TextColumn("Category"),
                                 "Amount": st.column_config.NumberColumn("Total Amount", format="₹%.2f"
)
                             },
                             hide_index=True,
                             use_container_width=True
                             )    
                
                fig = px.pie(
                    category_totals,
                    names="Category",   
                    values="Amount",
                    title="Expenses by Category",
                )
                st.plotly_chart(fig, use_container_width=True)

            with tab2:
                st.subheader("Payments Summary")
                st.metric ("Total Payments", f"₹{credits_df['Amount'].sum():,.2f}")
                st.dataframe(credits_df)


if __name__ == "__main__":
    main()
