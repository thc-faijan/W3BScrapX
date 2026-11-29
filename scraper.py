import requests

# Fetching data about Mars using query parameters, REST API, and custom headers
url = 'https://en.wikipedia.org/w/api.php'
# TODO: Update the code to fetch details about Jupiter instead and add the headers
params = {
    'action': 'query',
    'prop': 'info',
    'titles': 'Jupiter',
    'format': 'json'
}
headers = {
    'User-Agent': 'BasicPythonWebRequestsCourse/1.0 (example@example.com)'
}
response = requests.get(url, params=params, headers=headers)

if response.ok:
    print(response.json()['query']['pages'])  # Prints information about Mars page 
    