import json

# from curl_cffi import requests
import requests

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
    "latitude": -6.1765650999999995,
    "longitude": 106.8305901
}

pmy_request = requests.post(url,headers=headers,json=payload)

print(pmy_request.text)