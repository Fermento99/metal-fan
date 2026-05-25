from selenium import webdriver
from site_crawlers.rock_for_people import main_rfp
from site_crawlers.rock_for_people_timetable import main_rfp_timetable

FESTIVALS = ['rfp', 'rfp-timetable']

def choose_crawler(name: str):
    if name in FESTIVALS:
        driver = webdriver.Firefox()
        try:
            if name == 'rfp':
                return main_rfp(driver)
            if name == 'rfp-timetable':
                return main_rfp_timetable(driver)
        finally:
            driver.quit()
    else:
        raise NotImplementedError('crawler for festival {} is not implemented'.format(name))
