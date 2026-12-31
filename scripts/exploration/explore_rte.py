import requests
import json

URL = (
    "https://odre.opendatasoft.com/api/explore/v2.1/"
    "catalog/datasets/eco2mix-national-cons-def/records"
)

params = {
    "limit": 5,
    "order_by": "date_heure desc"
}

response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()

data = response.json()

print(json.dumps(data, indent=4, ensure_ascii=False))