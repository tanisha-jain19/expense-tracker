import pandas as pd
import streamlit as st
import sqlite3 as sql

conn = sql.connect("expense.db")
c = conn.cursor()

c.execute('''create table if not exists expense(id integer primary key autoincrement, category text, amount int, date text)''')
conn.commit()

def add_expense(category, amount, date):
    c.execute('''insert into expense(category, amount, date) values (?,?,?)''',(category, amount, date))
    conn.commit()

def view_expense():
    c.execute('''select * from expense''')
    data = c.fetchall()
    df = pd.DataFrame(data, columns = ['ID', 'Category', 'Amount', 'Date'])
    return df

def delete_expense(id):
    c.execute('''delete from expense where id=?''',(id,))
    conn.commit()

def update_expense(id, category, amount, date):
    c.execute('''update expense set category=?, amount=?, date=? where id=?''',(category, amount, date, id))
    conn.commit()

def expense_app():
    st.set_page_config('Expense Tracker')
    st.title(":moneybag: Expense Tracker :money_with_wings:")
    choice = st.sidebar.selectbox('Options', ['New Expense', 'View All Expenses', 'Update Expense', 'Delete Expense'])

    if choice == 'New Expense':
        st.subheader("Enter Your Expenses")
        category = st.text_input('Enter Expense Category')
        amt = st.number_input('Enter Amount')
        date = st.date_input("Enter Date")
        if st.button('Save'):
            add_expense(category, amt, date)
            st.success(":white_check_mark: Expense Added Successfully!")
    
    elif choice == 'View All Expenses':
        st.subheader("All Expenses Details")
        df = view_expense()
        st.dataframe(df)

    elif choice == 'Delete Expense':
        st.subheader("Delete Your Expense")
        df = view_expense()
        st.dataframe(df)
        id_to_delete = int(st.number_input("Select ID to be Deleted"))
        st.subheader(f"Are you sure you want to delete record at ID {id_to_delete}?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button('Yes'):
                delete_expense(id_to_delete)
                st.success(":white_check_mark: Expense Deleted!")
        with col2:
            if st.button('No'):
                st.info(":white_check_mark: Deletion Cancelled!")

    elif choice == 'Update Expense':
        st.subheader("Enter Updated Details")
        selected_id = int(st.number_input("Select ID to be updated"))
        category_upd = st.text_input("Enter Updated Expense Category")
        amt_upd = st.number_input("Enter Updated Amount")
        date_upd = st.date_input("Enter Updated Date")
        if st.button("Save"):
            update_expense(selected_id, category_upd, amt_upd, date_upd)
            st.success(":white_check_mark: Expense Updated!")

expense_app()