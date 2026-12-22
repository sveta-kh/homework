import streamlit as st

st.title("Personal Budget Tracker")
st.caption("Track your daily expenses")

expense = st.text_input("Expense name")

amount = st.number_input("Amount", min_value = 0.0)

category = st.selectbox("Category", ["Food", "Transport", "Health", "Shopping", "Other"])

if "expenses" not in st.session_state or not isinstance(st.session_state.expenses, list):
    st.session_state.expenses = []

if st.button("Add expense"):
    if expense.strip() and amount > 0:
        st.session_state.expenses.append({
            "Expense": expense,
            "Amount": amount,
            "Category": category
        })
        st.success("Expense added!")
    else:
        st.warning("Enter an expense name adn amount greater then 0.")

st.subheader("Expense History")

selected_category = st.sidebar.selectbox("Filter by category",
    ["All", "Food", "Transport","Health", "Shopping", "Other"])

filtered_expenses = []

for item in st.session_state.expenses:
    if selected_category == "All" or item["Category"] == selected_category:
        filtered_expenses.append(item)
        
if st.session_state.expenses:
    st.dataframe(filtered_expenses)
    total = 0
    for item in st.session_state.expenses:
        total += item["Amount"]

    st.metric("Total Expenses", f"{total:.2f} GEL")
else:
    st.info("No expenses added yet.")

if st.sidebar.button("Clear expenses"):
    st.session_state.expenses = []
    st.rerun()
    

