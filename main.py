from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd

#Sleep for n Seconds Function
def web_driver_sleep(seconds = 1):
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
web_driver_sleep(seconds = 2)

#Reject Cookies
reject_cookies_button = web_driver.find_element(by = By.XPATH,
                                                value = '//button[text()="Reject All"]')
reject_cookies_button.click()

#Sleep
web_driver_sleep()

#Page Number Enumerator
page_number = 1

#Open (or Create from Scratch) a .CSV File
try:
    with open("top_500_games_data.csv") as file:
        pass
except FileNotFoundError:
    with open("top_500_games_data.csv", mode = 'w') as file:
        pass

complete_age_rating_series = pd.Series([])

while page_number <= 21:
    #Scrape Data from the Web Page
    page_content = web_driver.page_source
    soup = BeautifulSoup(page_content, 'lxml')
    #Get Game Ranking
    game_ranking_tag = soup.select(selector = ".c-finderProductCard_titleHeading span:nth-of-type(1)")
    game_ranking = [int(ranking.text.strip(".")) for ranking in game_ranking_tag]
    #Get Game Title
    game_title_tag = soup.select(selector = ".c-finderProductCard_titleHeading span:nth-of-type(2)")
    game_title = [title.text.strip(".") for title in game_title_tag]
    #Get Game Release Date
    game_release_tag = soup.select(selector = "div.c-finderProductCard_meta .u-text-uppercase")
    game_release = [date.text.strip() for date in game_release_tag]
    #Get Game Description
    game_description_tag = soup.select(selector = "div.c-finderProductCard_description span")
    game_description = [description.text.strip() for description in game_description_tag]
    #Get Game Rating
    game_rating_tag = soup.select(selector = "div.c-siteReviewScore span")
    game_rating = [int(rating.text.strip()) for rating in game_rating_tag]

    #Create DataFrame to Add
    games_in_page_df = pd.DataFrame({'Ranking' : game_ranking,
                                     'Title' : game_title,
                                     'Description' : game_description,
                                     'Metascore' : game_rating,
                                     'Release Date' : game_release})
    if page_number == 1:
        games_in_page_df.to_csv('top_500_games_data.csv', index = False)
    else:
        games_in_page_df.to_csv('top_500_games_data.csv', header = False, mode = 'a',
                                index = False)
    #Sleep
    web_driver_sleep(seconds = 4)

    #Go to Next Page
    next_page_arrow = web_driver.find_element(by = By.CSS_SELECTOR,
                                              value = "span.c-navigationPagination_item--next")
    # noinspection PyUnresolvedReferences
    next_page_arrow.click()
    #Increase Page Number
    page_number += 1
    #Sleep
    web_driver_sleep(seconds = 2)