import requests

url = "http://localhost:8000/start_interview"
files = {'resume': ('temp_resume.txt', open('temp_resume.txt', 'rb'), 'text/plain')}
data = {'name': 'Test', 'user_id': '123', 'mode': 'text'}

response = requests.post(url, files=files, data=data)
print(response.status_code)
print(response.text)
