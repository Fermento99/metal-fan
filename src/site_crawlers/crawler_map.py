from selenium import webdriver
from site_crawlers.rock_for_people import main_rfp

FESTIVALS = ['rfp']

def choose_crawler(name: str):
    if name in FESTIVALS:
        driver = webdriver.Firefox()
        try:
            if name == 'rfp':
                return main_rfp(driver)
        finally:
            driver.quit()
    else:
        raise NotImplementedError('crawler for festival {} is not implemented'.format(name))
