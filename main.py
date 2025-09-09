import pandas as pd
import gspread as gs
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

import os
from dotenv import load_dotenv

# loading Google credentials
load_dotenv()
cred = os.getenv("GOOGLE_CREDENTIALS")

#Getting data from spreadsheet
gc = gs.service_account(filename=cred) # authorization part
spreadsheet = gc.open("skins") #opening the selected spreadsheet
sheet = spreadsheet.sheet1 # selecting the specific sheet
data = sheet.get_all_records() # getting all data from the sheet
skins_df = pd.DataFrame(data) #turning it into a DataFrame
skins_list = skins_df['Skins'].tolist() # turning the DF into a list
skins_list.pop(-1) # removes TOTAl

# Initializing webdriver
driver = webdriver.Firefox()
search_link ='https://steamcommunity.com/market/search?q='

def fix_space(skin):
    return skin.replace(" ",'+')

def get_price(skin):
    driver.get(f'{search_link}+{fix_space(skin)}')
    price = driver.find_element(By.CSS_SELECTOR,'span.normal_price').text
    index = price.find('$')
    price = float(price[index+1:-3])
    return price


today = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
sheet.insert_cols([[str(today)]], col=2)

index = 0
for skin in skins_list:
    price = get_price(skin)
    sheet.update_cell(index+2,2,price)
    index+=1

driver.quit()
    

