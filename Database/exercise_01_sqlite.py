import sqlite3

connection = sqlite3.connect('test.db')

print("Database connection successfull")

connection.close()