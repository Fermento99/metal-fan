from selenium import webdriver
from selenium.webdriver.common.by import By
import re

main_url = "https://rockforpeople.cz/en/harmonogram/"
day_container_selector = ".timetable__day"
day_container_header_selector = ".timetable__day__heading"
stage_name_selector = ".timetable-stage-name"
stage_timetable_selector = ".timetable__stagetime"
entry_selector = '.timetable__entry[data-type="lineup"]'
entry_band_name_selector = ".name"
entry_time_selector = ".time"


def main_rfp_timetable(driver: webdriver.Firefox):
    print("rock for people - timetable")

    driver.get(main_url)
    days = driver.find_elements(By.CSS_SELECTOR, day_container_selector)

    output = []

    for day in days:
        day_name = day.find_element(By.CSS_SELECTOR, day_container_header_selector).text
        stages = day.find_elements(By.CSS_SELECTOR, stage_name_selector)
        stage_map = {stage.get_attribute("data-stage"): stage.text for stage in stages}

        stage_timetables = day.find_elements(By.CSS_SELECTOR, stage_timetable_selector)

        for timetable in stage_timetables:
            stage_code = timetable.get_attribute("data-stage")
            stage_name = stage_map[stage_code]
            
            entries = timetable.find_elements(By.CSS_SELECTOR, entry_selector)

            for entry in entries:
                name = entry.find_element(
                    By.CSS_SELECTOR, entry_band_name_selector
                ).text
                time = entry.find_element(By.CSS_SELECTOR, entry_time_selector).text
                start, end = time.split(' – ')

                band_entry = {
                    "day": day_name,
                    "stage": stage_name,
                    "start": start,
                    "end": end,
                    "band_name": name,
                }

                output.append(band_entry)

    return output
