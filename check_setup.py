import os, sqlite3
import pandas as pd
from langchain_groq import ChatGroq
import duckdb
from dotenv import load_dotenv

print("requirements correctly installed")


load_dotenv()
print("key :", os.getenv('GROQ_API_KEY'))

print(".env working properly")


con = sqlite3.connect("data/sql_database/sales.db")
print("orders in our db : ", pd.read_sql("SELECT COUNT(*) FROM orders;", con))

print("sql connection working")


print("Target rows:", len(pd.read_excel("data/excel/targets_2018.xlsx", sheet_name="Monthly_Targets")))

print("reviews:", len(pd.read_csv("data/csv/order_reviews.csv")))


print('DuckDB check :', duckdb.sql("SELECT 1+1").fetchall())

# lets check groq llm

llm = ChatGroq(model="openai/gpt-oss-120b")
print("LLM response:", llm.invoke("Say 'hi' ").content)
