import requests

API_URL = "https://us1.locationiq.com/v1/search.php"

# Your unique private_token should replace the value of the private_token variable.
# To know how to obtain a unique private_token please refer to the README file for this script.
PRIVATE_TOKEN = "Your_private_token"

def get_geocode_data(address):
    data = {
        'key': PRIVATE_TOKEN,
        'q': address,
        'format': 'json'
    }
    response = requests.get(API_URL, params=data)
    return response.json()
