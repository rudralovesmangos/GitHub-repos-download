import requests
import zipfile
import io
import os

link = input("Enter Github Repo Link: ")

parts = link.rstrip("/").split("/")

owner = parts[-2]
repo = parts[-1]

url = f"https://github.com/{owner}/{repo}/archive/refs/heads/main.zip"

response = requests.get(url)

if response.status_code == 200:
    folder = os.path.dirname(os.path.abspath(__file__))
    zipFile = zipfile.ZipFile(io.BytesIO(response.content))
    zipFile.extractall(folder)
    zipFile.close()
    print(f"Downloading {link} was Successful!")
else:
    print(f"Downloading {link} Failed!")

