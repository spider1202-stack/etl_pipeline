import pandas as pd
import requests
from bs4 import BeautifulSoup

def extract_csv(file_path):
    df = pd.read_csv(file_path)
    return df

def extract_json(file_path):
    df = pd.read_json(file_path)
    return df

def extract_api(url):
    response = requests.get(url)
    data = response.json()
    df = pd.DataFrame(data)
    return df

def extract_web(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")  # assuming a table exists
    df = pd.read_html(str(table))[0]
    return df