import requests

data = [
    {"timestamp": "2023-07-10T08:00:21.123Z", "polymer": "aBbbACdcD"},
    {"timestamp": "2023-07-10T08:00:27.321Z", "polymer": "mSMasdaPospoPOsjoidmmdDhSSoisd"},
    {"timestamp": "2023-07-10T08:06:18.333Z", "polymer": "aBD"}
]

response = requests.post("http://127.0.0.1:8000/polymers", json=data)
print(response.status_code)
print(response.json())
