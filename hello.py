import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200
print('*')
print('**')
print('***')
print('****')
string = "My name is Boona"
first_name ="Boona"
last_name ="Annet"
full_name = first_name + '' + last_name
long_dish = "_" * 12
print(long_dish)
print(full_name)