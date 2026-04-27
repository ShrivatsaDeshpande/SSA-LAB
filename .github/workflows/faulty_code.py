from flask import Flask, request, render_template
import sqlite3
import os

app = Flask(__name__)

# VULNERABILITY 1: Hardcoded secret key
app.secret_key = 'super_secret_key_123' 

def get_db():
    # VULNERABILITY 2: Insecure database handling
    # (Directly using 'users.db' without sanitization)
    return sqlite3.connect('users.db')

@app.route('/debug/env')
def debug_env():
    # VULNERABILITY 3: Information Exposure
    # Exposing environment variables to the browser
    return str(os.environ)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    conn = get_db()
    cursor = conn.cursor()
    
    # VULNERABILITY 4: SQL Injection
    # Using f-strings to build queries
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    user = cursor.execute(query).fetchone()
    
    if user:
        return "Login successful"
    else:
        # VULNERABILITY 5: Verbose error messages / User Enumeration
        return f"User {username} not found", 401

if __name__ == '__main__':
    app.run(debug=True) # VULNERABILITY 6: Debug mode ON in production