"""ETL pipeline for the largest banks data."""

from datetime import datetime

import pandas as pd
import requests
from bs4 import BeautifulSoup


def log_progress(message):
    """Log a timestamped message to code_log.txt and print it."""
    timestamp_format = "%Y-%m-%d %H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)

    with open("code_log.txt", "a", encoding="utf-8") as f:
        f.write(timestamp + " : " + message + "\n")

    print(timestamp + " : " + message)


def extract(url):
    """Extract the largest banks by market capitalization from Wikipedia."""
    headers = {"User-Agent": "Mozilla/5.0"}
    page = requests.get(url, headers=headers, timeout=10).text
    data = BeautifulSoup(page, "html.parser")
    df = pd.DataFrame(columns=["Name", "MC_USD_Billion"])

    tables = data.find_all("tbody")
    rows = tables[-1].find_all("tr")

    for row in rows[2:]:
        col = row.find_all("td")
        if len(col) != 0:
            data_dict = {
                "Name": col[0].text.strip(),
                "MC_USD_Billion": float(col[2].text.strip())
            }
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)

    return df


log_progress("Starting the banks project script...")
log_progress("Data extraction started")
banks_df = extract("https://en.wikipedia.org/wiki/List_of_largest_banks")
log_progress("Data extraction completed")
print(banks_df)
