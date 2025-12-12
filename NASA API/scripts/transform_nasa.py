import pandas as pd
import json
import glob
import os

def transform_nasa_apod():
    os.makedirs("../data/staged", exist_ok=True)

    # Load latest NASA APOD JSON file
    latest_file = sorted(glob.glob("../data/raw/nasa_apod_*.json"))[-1]
    with open(latest_file, "r") as f:
        data = json.load(f)

    df = pd.DataFrame([{
        "date": data.get("date"),
        "title": data.get("title"),
        "explanation": data.get("explanation"),
        "media_type": data.get("media_type"),
        "image_url": data.get("hdurl") or data.get("url"),
        "inserted_at": pd.Timestamp.now()
    }])

    output_path = "../data/staged/nasa_apod_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Transformed NASA APOD saved to: {output_path}")
    return df


if __name__ == "__main__":
    transform_nasa_apod()
