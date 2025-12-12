import os
import json
from pathlib import Path
from datetime import datetime
import requests

data_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
data_dir.mkdir(parents=True, exist_ok=True)

NASA_KEY = os.getenv("NASA_API_KEY")   # export NASA_API_KEY="your_key"

def extract_nasa_apod():
    url = "https://api.nasa.gov/planetary/apod?api_key=MeQHhynLANvNpFwHqXawS3vkTuYCWR9VDYCSKtaB"
    params = {
        "api_key": NASA_KEY,
        "hd": "true"
    }

    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()

    filename = data_dir / f"nasa_apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data, indent=2))

    print(f"NASA APOD data saved to: {filename}")
    return data


if __name__ == "__main__":
    extract_nasa_apod()
