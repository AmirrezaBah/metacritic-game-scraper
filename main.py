from bs4 import BeautifulSoup
from selenium import webdriver

#Metacritics Top Rated Games URL
metacritic_url = "https://www.metacritic.com/browse/game/"

#Initializing Chrome Options Object
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

#Initializing Web Driver
web_driver = webdriver.Chrome(options = chrome_options)

#Open Web Page
web_driver.get(url = metacritic_url)