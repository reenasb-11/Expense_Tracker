from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# --- Initialize database ---
def init_db():
    conn = sqlite3.connect('expenses.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS expenses (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        income REAL DEFAULT 0,
                        expenses REAL DEFAULT 0,
                        category TEXT NOT NULL,
                        date TEXT NOT NULL
                    )''')
    conn.close()

init_db()


# --- Home Page ---
@app.route('/')
def index():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row
    records = conn.execute('SELECT * FROM expenses').fetchall()

    # Calculate totals
    total_income = sum(row['income'] for row in records)
    total_expenses = sum(row['expenses'] for row in records)
    balance = total_income - total_expenses

    conn.close()

    # Pass all variables to template
    return render_template('index.html',
                           total_income=total_income,
                           total_expenses=total_expenses,
                           balance=balance,
                           records=records)


# --- Add New Record ---
@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    income = request.form.get('income', 0)
    expenses = request.form.get('expenses', 0)
    category = request.form['category']
    date = request.form['date']

    conn = sqlite3.connect('expenses.db')
    conn.execute('INSERT INTO expenses (title, income, expenses, category, date) VALUES (?, ?, ?, ?, ?)',
                 (title, income, expenses, category, date))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))


# --- Delete Record ---
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('expenses.db')
    conn.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))



# --- Run the App ---
if __name__ == '__main__':
    app.run(debug=True)

