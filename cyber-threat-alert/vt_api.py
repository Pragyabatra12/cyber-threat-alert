import requests
import json

def check_ip(ip, api_key):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
    headers = {"x-apikey": api_key}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        score = data['data']['attributes']['last_analysis_stats']['malicious']
        return score
    else:
        return None

def check_hash(file_hash, api_key):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {"x-apikey": api_key}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        score = data['data']['attributes']['last_analysis_stats']['malicious']
        return score
    else:
        return None
