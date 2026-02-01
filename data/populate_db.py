import os
import sqlite3
import csv
import logging
import sys

RAW_DIR = 'raw'
DB_PATH = 'app.db'

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def csv_to_table(cursor, csv_path, table_name):
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
        columns = ', '.join([f'"{h}" TEXT' for h in headers])
        cursor.execute(f'CREATE TABLE IF NOT EXISTS "{table_name}" ({columns});')
        placeholders = ', '.join(['?'] * len(headers))
        for row in reader:
            cursor.execute(f'INSERT INTO "{table_name}" VALUES ({placeholders});', row)
    logging.info(f'Table `{table_name}` created and populated from `{csv_path}`.')

def main():
    if not os.path.isdir(RAW_DIR):
        logging.error(f'RAW_DIR `{RAW_DIR}` does not exist.')
        sys.exit(1)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    for filename in os.listdir(RAW_DIR):
        if filename.endswith('.csv'):
            table = os.path.splitext(filename)[0]
            csv_path = os.path.join(RAW_DIR, filename)
            csv_to_table(cur, csv_path, table)
    conn.commit()
    conn.close()
    logging.info('All tables have been created and populated successfully.')

if __name__ == '__main__':
    main()