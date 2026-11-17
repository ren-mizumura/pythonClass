from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from IPython.display import Image, display
import os, subprocess
from bs4 import BeautifulSoup

options = webdriver.ChromeOptions()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1280,900")

# service = ChromeService(
#     executable_path="/usr/local/bin/chromedriver",
#     service_args=["--verbose"]
# )

# driver = webdriver.Chrome(service=service, options=options)
driver = webdriver.Chrome(options=options)

url = 'https://www.yahoo.co.jp/'
driver.get(url)
data = driver.page_source.encode('utf-8')

soup = BeautifulSoup(data,'html.parser')
soup = soup.find(id = 'tabpanelTopics1')
links = soup.select('article h1 span')

for a in links:
    print(a.contents[0])