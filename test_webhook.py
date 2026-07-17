import requests

user_message = "Who is the best football player in the world? just one name no bs!" #Gpt-5-mini said 'Leo messi' because ofcourse hes the 'Goooooat'!

request_message = {"message": user_message}

url = "https://chetah.app.n8n.cloud/webhook-test/3c2bd09d-9c95-4b5d-9bfb-6367304148ed"

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"])