from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
import time
import pandas as pd

METACRITIC_URL = 'https://www.metacritic.com/browse/game/'
OUTPUT_FILE = 'top_500_games_data.csv'
MAX_PAGES = 21
MAX_GAMES = 500
TITLE_SELECTOR = '.c-finderProductCard_titleHeading'
NEXT_SELECTOR = 'span.c-navigationPagination_item--next'
COLUMNS = ['Ranking', 'Title', 'Description', 'Metascore', 'Release Date']


def text_of(element, selector):
    tag = element.select_one(selector)
    return tag.get_text(strip=True) if tag else None


def number_or_none(value):
    try:
        return int(value.rstrip('.')) if value else None
    except ValueError:
        return None


def extract_games(html):
    """Extract one record per game card, preserving missing fields."""
    soup = BeautifulSoup(html, 'lxml')
    games = []
    for heading in soup.select(TITLE_SELECTOR):
        card = heading.find_parent(class_=lambda value: value in (
            'c-finderProductCard', 'c-finderProductCard_container'))
        if card is None:
            continue
        ranking = number_or_none(text_of(heading, 'span:nth-of-type(1)'))
        title = text_of(heading, 'span:nth-of-type(2)')
        if ranking is None or not title:
            continue
        games.append({
            'Ranking': ranking,
            'Title': title,
            'Description': text_of(card, 'div.c-finderProductCard_description span'),
            'Metascore': number_or_none(text_of(card, 'div.c-siteReviewScore span')),
            'Release Date': text_of(card, 'div.c-finderProductCard_meta .u-text-uppercase'),
        })
    return games


def page_signature(games):
    return tuple((game['Ranking'], game['Title']) for game in games)


def wait_for_games(driver, previous=()):
    def new_page(browser):
        games = extract_games(browser.page_source)
        return games if games and page_signature(games) != previous else False
    return WebDriverWait(driver, 20).until(new_page)


def main():
    driver = None
    seen = set()
    count = 0

    try:
        # Selenium Manager locates a compatible Chrome WebDriver when available.
        driver = webdriver.Chrome()
        driver.get(METACRITIC_URL)

        # The cookie prompt may not appear in every browsing session.
        try:
            WebDriverWait(driver, 4).until(EC.element_to_be_clickable(
                (By.XPATH, '//button[text()="Reject All"]'))).click()
        except TimeoutException:
            pass

        games = wait_for_games(driver)
        for page_number in range(1, MAX_PAGES + 1):
            # Avoid duplicate records and retain the original output columns.
            rows = []
            for game in games:
                key = (game['Ranking'], game['Title'])
                if key not in seen:
                    seen.add(key)
                    rows.append(game)
                if count + len(rows) >= MAX_GAMES:
                    break

            if not rows:
                print(f'No new ranked games on page {page_number}; stopping.')
                return 1

            frame = pd.DataFrame(rows, columns=COLUMNS)
            frame['Metascore'] = frame['Metascore'].astype('Int64')
            frame.to_csv(OUTPUT_FILE, index=False, mode='w' if count == 0 else 'a',
                         header=count == 0, encoding='utf-8')
            count += len(rows)
            print(f'Page {page_number}: {count} games exported.')

            if count >= MAX_GAMES or page_number == MAX_PAGES:
                break

            # Retain a modest delay between requests and wait for new results.
            time.sleep(4)
            previous = page_signature(games)
            next_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, NEXT_SELECTOR)))
            next_button.click()
            games = wait_for_games(driver, previous)

        print(f'Exported {count} games to {OUTPUT_FILE}.')
        if count < MAX_GAMES:
            print(f'Collected fewer than the target of {MAX_GAMES} games.')
        return 0

    except (WebDriverException, OSError) as error:
        print(f'Scraping stopped: {error}')
        if count:
            print(f'The CSV contains {count} games exported before the error.')
        else:
            print('No games were exported; an existing CSV has not been deliberately cleared.')
        return 1

    finally:
        if driver is not None:
            try:
                driver.quit()
            except WebDriverException:
                pass


if __name__ == '__main__':
    raise SystemExit(main())
