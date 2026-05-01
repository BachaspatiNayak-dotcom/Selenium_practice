from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import Edge, EdgeOptions
from time import sleep
import os

opts=ChromeOptions()
opts.add_experimental_option("detach",True)

# path=os.path.abspath("../downloaded_files")
# path=r"C:\Users\sachin\Desktop\E1_Selenium\selenium_practice\downloaded_files"
# sachin={
#     "safebrowsing.enabled":True,
#     "download.default_directory":path
# }
# opts.add_experimental_option("prefs",sachin)
driver=Chrome(opts)
driver.get("https://www.google.com/")
driver.maximize_window()

# FILE UPLOAD
# driver.implicitly_wait(10)
# driver.find_element("xpath","//a[text()='Register']").click()
# sleep(3)
# driver.find_element("xpath","//div[@class='focusable optionWrap  ']").click()
# sleep(3)
# upload_btn=driver.find_element("id","resumeUpload")
# path=r"C:\Users\sachin\Downloads\Bachaspati_Nayak_software_engineer (2).pdf"
# upload_btn.send_keys(path)

# DOWNLOADING FILE IN A SPECIFIC FOLDER
# driver.find_element("xpath","//a[text()='Download Python install manager']").click()
try:
    assert "Facebook" in driver.title
except:
    driver.save_screenshot("error1.png")
else:
    print("Test case passed")
finally:
    print("Script Executed Ended")


