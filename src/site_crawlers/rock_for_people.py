from selenium import webdriver
from selenium.webdriver.common.by import By
import re


main_url = 'https://rockforpeople.cz/en/lineup/'
spotify_iframe_selector = 'iframe'
card_selector = 'a.card--lineup'
name_selector = 'article.band h1'
stage_day_selector = '.rfp-article__body > .sidebar > .sticky > p > span'
country_code_ptrn = r'<sup>(.*)<\/sup>'
artist_id_ptrn = r'artist\/(\w+)\?'

def main_rfp(driver: webdriver.Firefox):
    print('rock for people')
    
    driver.get(main_url)
    cards = driver.find_elements(By.CSS_SELECTOR, card_selector)

    band_urls = [card.get_attribute('href') for card in cards]
    country_code_matcher = re.compile(country_code_ptrn)
    artist_id_matcher = re.compile(artist_id_ptrn)

    output = []
    
    for url in band_urls:
        driver.get(url)

        header = driver.find_element(By.CSS_SELECTOR, name_selector).get_attribute('innerHTML')
        match = country_code_matcher.search(header)

        if match is None:
            continue
        
        band_name = header[0:match.start()].strip()
        country_code = match.group(1)

        stage_day_elements = driver.find_elements(By.CSS_SELECTOR, stage_day_selector)
        stage, day = [elem.text for elem in stage_day_elements]

        try:
            spotify_iframe_link = driver.find_element(By.CSS_SELECTOR, spotify_iframe_selector).get_attribute('src')
            spotify_id = artist_id_matcher.search(spotify_iframe_link).group(1)
            spotify_link = 'https://open.spotify.com/artist/{}'.format(spotify_id)
        except:
            spotify_link = ''

        band_entry = {
            "band_name": band_name,
            "country_code": country_code,
            "stage": stage,
            "day": day,
            "spotify_link": spotify_link,
            "lineup_link": url,
        }

        output.append(band_entry)
        print(band_name)

    return output
