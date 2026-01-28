import sqlite3

conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    income REAL NOT NULL,
    expenses REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL
)
''')

# Optional sample data
cursor.executemany('''
INSERT INTO expenses (title, income, expenses, category, date)
VALUES (?, ?, ?, ?, ?)
''', [
    ('Salary', 50000, 0, 'Job Income', '2025-11-01'),
    ('Grocery', 0, 3000, 'Food', '2025-11-03'),
    ('Electric Bill', 0, 1500, 'Utilities', '2025-11-05'),
    ('Freelance', 8000, 0, 'Side Income', '2025-11-06'),
    ('Dinner', 0, 1200, 'Entertainment', '2025-11-08')
])

conn.commit()
conn.close()

print("✅ Database 'expenses.db' created successfully!")
