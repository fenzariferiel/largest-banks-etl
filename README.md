Largest Banks ETL
A small end-to-end ETL pipeline in Python that extracts the world's largest banks by market capitalisation, converts the values into GBP, EUR and INR, and loads the result into CSV and SQLite.
Built as a learning project while completing the IBM Data Engineering Professional Certificate, and rebuilt function by function so every stage can be explained.
Pipeline
Stage
Function
What it does
Logging
log_progress(message)
Timestamps each stage to code_log.txt and prints it
Extract
extract(url, table_attribs)
Fetches an archived Wikipedia table with requests, parses it with BeautifulSoup, builds a DataFrame of bank name and market cap (USD billions)
Transform
transform(df, csv_path)
Reads exchange rates from CSV and adds GBP, EUR and INR market-cap columns, rounded to 2 decimals
Load
load_to_csv(df, output_path)
Writes the DataFrame to Largest_banks_data.csv
Load
load_to_db(df, sql_connection, table_name)
Loads the DataFrame into SQLite (Banks.db, table Largest_banks)
Verify
run_queries(query, sql_connection)
Runs SQL checks: full table, average market cap in GBP, top 5 banks
Tech
Python · pandas · requests · BeautifulSoup · NumPy · SQLite · SQL
Run it
pip install -r requirements.txt
python src/etl.py
What I learned
Structuring a pipeline as small, testable functions with logging between stages
Parsing HTML tables and cleaning numeric text into typed data
Using a rate table to derive new columns with pandas
Loading to both flat files and a relational database, then verifying with SQL
