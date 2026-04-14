import requests
import urllib3
import warnings

urllib3.disable_warnings()
warnings.filterwarnings("ignore")

url = "https://api.chucknorris.io/jokes/random"

response = requests.get(url, verify=False)
data = response.json()

print(data["value"])