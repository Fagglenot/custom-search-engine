from exa_py import Exa

exa = Exa('your_api_key_here')

query = input('Search here: ')

response = exa.search(
  query,
  num_results=5,
  type='keyword',
  include_domains=['https://www.tiktok.com'],#just tiktok videos, change to other domains as needed
)

for result in response.results:
  print(f'Title: {result.title}')
  print(f'URL: {result.url}')
  print()# To run this code, ensure you have the exa_py package installed and replace 'YOUR_KEY_HERE' with your actual Exa API key.