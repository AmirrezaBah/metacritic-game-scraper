from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#Sleep for n Seconds Function
def web_driver_sleep(seconds = 3):
    time.sleep(seconds)

#Metacritics Top Rated Games URL
metacritic_url = "https://www.metacritic.com/browse/game/"

#Initializing Chrome Options Object
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

#Initializing Web Driver
web_driver = webdriver.Chrome(options = chrome_options)

#Open Web Page
web_driver.get(url = metacritic_url)

#Sleep (To Make Sure that the Page is Shown Before Trying to Click on Button)
web_driver_sleep()

#Reject Cookies
reject_cookies_button = web_driver.find_element(by = By.XPATH,
                                                value = '//button[text()="Reject All"]')
reject_cookies_button.click()