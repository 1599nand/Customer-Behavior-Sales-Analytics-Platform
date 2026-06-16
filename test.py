import requests

url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
print("Downloading your dataset... please wait...")

response = requests.get(url)

with open("Telco-Customer-Churn.csv", "wb") as f:
    f.write(response.content)

print("Finished! Look at your left sidebar, the file is there!")