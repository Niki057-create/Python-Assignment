import configparser
import json
import sqlite3
import os
from flask import Flask, jsonify

CONFIG_FILE = 'D:/old LAPTOP/HeroVired/Python/config.ini'

DB_FILE = 'config_data.db'

app = Flask(__name__)

def parse_config_file(file_path):
    config_data = {}
    parser = configparser.ConfigParser()
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file '{file_path}' not found.")
    
    try:
        parser.read(file_path)
        for section in parser.sections():
            config_data[section] = dict(parser.items(section))
        return config_data
    except Exception as e:
        raise Exception(f"Error reading config file: {e}")

def save_to_database(data, db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS config (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL
        )
    ''')
    
    cursor.execute('DELETE FROM config')  # Clear previous data
    cursor.execute('INSERT INTO config (data) VALUES (?)', (json.dumps(data),))
    conn.commit()
    conn.close()

def load_from_database(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('SELECT data FROM config LIMIT 1')
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return json.loads(row[0])
    else:
        return {}

@app.route("/config", methods=["GET"])
def get_config():
    try:
        data = load_from_database(DB_FILE)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    try:
        print("Parsing configuration file...")
        config = parse_config_file(CONFIG_FILE)
        print("Saving to database...")
        save_to_database(config, DB_FILE)
        print("Starting server at http://127.0.0.1:5000/config ...")
        app.run(debug=True)
    except FileNotFoundError as fnf:
        print(f"❌ {fnf}")
    except Exception as err:
        print(f"❌ An error occurred: {err}")
