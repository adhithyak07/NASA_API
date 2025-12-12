import os
import time
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv

# Initialize Supabase
load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def load_nasa_apod():
    csv_path = "../data/staged/nasa_apod_cleaned.csv"
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)

    # Convert timestamps to ISO format
    df["inserted_at"] = pd.to_datetime(df["inserted_at"]).dt.strftime("%Y-%m-%dT%H:%M:%S")

    # Replace NaN → None
    df = df.where(pd.notnull(df), None)

    # Build SQL INSERT
    r = df.iloc[0]  # Only one row for APOD
    insert_sql = f"""
        INSERT INTO nasa_apod 
        (date, title, explanation, media_type, image_url, inserted_at)
        VALUES (
            '{r['date']}',
            '{r['title'].replace("'", "''")}',
            '{r['explanation'].replace("'", "''")}',
            '{r['media_type']}',
            '{r['image_url']}',
            '{r['inserted_at']}'
        );
    """

    supabase.rpc("execute_sql", {"query": insert_sql}).execute()

    print("Inserted NASA APOD record into Supabase.")

if __name__ == "__main__":
    load_nasa_apod()
