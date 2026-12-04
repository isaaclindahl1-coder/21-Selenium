"""
Selenium - third party package that allows us to automate interactions with a web browser.
Commonly used for software testing, data collection, and repetitive browser tasks
"""
# Work with cookie clicker:
# https://orteil.dashnet.org/cookieclicker/

from selenium import webdriver
from selenium.webdriver import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
from dotenv import load_dotenv

load_dotenv()

username = os.getenv("DD_USERNAME")
password = os.getenv("DD_PASSWORD")

driver = webdriver.Chrome()
driver.get("https://ects-cmp.com/ClassCompanions/DailyDiscussion")


username_field = WebDriverWait(driver, 30).until(
    EC.visibility_of_element_located((By.ID, "username")))

username_field.clear()
username_field.send_keys(username)

password_field = WebDriverWait(driver, 30).until(
    EC.visibility_of_element_located((By.ID, "password")))

password_field.clear()
password_field.send_keys(password)

submit_btn = WebDriverWait(driver, 30).until(EC.element_to_be_clickable(
    (By.CSS_SELECTOR, "#loginForm > input[type=submit]")))
submit_btn.click()

imput_form =  WebDriverWait(driver, 30).until(EC.element_to_be_clickable(
    (By.ID, "ResponseTextForm_ifr")))

imput_form.click()
imput_form.send_keys("Mr. Klins Response")

input("Press enter to close the browser")
driver.quit()
 