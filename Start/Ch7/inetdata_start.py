# Example file for retrieving data from the internet
#
import urllib.request

# Open a URL and read the data
web_url = urllib.request.urlopen("https://www.example.com")
print("Result code: ", web_url.getcode())

data = web_url.read()
print(data)

