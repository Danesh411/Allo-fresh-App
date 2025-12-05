import json
import requests
import pydash as _
import pandas as pd
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

df = pd.read_excel("allo_freash_input.xlsx")
final_result = []

def process_row(row):
    fetch_lat = row["latitude"]
    fetch_lng = row["longitude"]

    url = "https://allofresh.id/rest/id_ID/V2/store-selection/stores/customer/save"

    headers = {
        "accept-encoding": "gzip",
        "content-length": "56",
        "content-type": "application/json",
        "device-ad-id": "1761629938830-4563499657279458827",
        "device-brand": "motorola",
        "device-id": "0ef2f85e-a52f-40b6-94cd-91d6cd8c9052",
        "device-model": "moto g(10) power",
        "fpid": "A80yCPsg6rx9Anr1KEHn",
        "host": "allofresh.id",
        "mobile-build-number": "20860200",
        "mobile-os": "android",
        "mobile-version": "2.86.2 (20860200)",
        "source-code": "83559",
        "traceparent": "00-690057ea00000000d3b2932b12ed4e15-4605ec043a2320d1-01",
        "tracestate": "dd=s:1;o:rum;p:4605ec043a2320d1",
        "user-agent": "Dart/3.5 (dart:io)",
        "weak-fpid": "3d633651b25bdced",
        "x-datadog-origin": "rum",
        "x-datadog-parent-id": "5045698460437913809",
        "x-datadog-sampling-priority": "1",
        "x-datadog-tags": "_dd.p.tid=690057ea00000000",
        "x-datadog-trace-id": "15254416701067709973",
    }

    payload = {
        "latitude": fetch_lat,
        "longitude": fetch_lng
    }

    pmy_request = requests.post(url, headers=headers, json=payload)
    message = _.get(pmy_request.json(),"message","")
    print(message)

    item = {
    "time_logged" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "name" : _.get(pmy_request.json(),"store.name","N/A"),
    "area" : _.get(pmy_request.json(),"store.city","N/A"),
    "latitude" : fetch_lat,
    "longitude" : fetch_lng,
    "app" : "allo fresh",
    "delivery_date" : datetime.now().strftime("%Y-%m-%d"),
    "delivery_slot" : "" if message =="" else"N/A"
    }

    final_result.append(item)



if __name__ == '__main__':
    MAX_THREADS = 1
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = [executor.submit(process_row, row) for _, row in df.iterrows()]

if final_result:
    print(final_result)
    OUTPUT_FILE = "allo_fresh_sample_30102025.xlsx"
    df = pd.DataFrame(final_result)
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"📁 Excel saved: {OUTPUT_FILE} with {len(final_result)} items.")
else:
    print("❌ No menu items found to save.")