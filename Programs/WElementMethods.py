from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys
opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

driver=Chrome(opts)
sleep(2)
driver.get("https://www.redbus.in/")
sleep(2)
driver.maximize_window()
sleep(4)

# FOR FLIPKART

# driver.find_element("xpath","//span[text()='✕']").click()
# sleep(2)
# search_box=driver.find_element("xpath","//input[@class='nw1UBF v1zwn25']")
# search_box.send_keys("burkha")
# sleep(2)
# search_box.submit()

# FOR NAUKRI

# driver.find_element("id","name").send_keys("Sachin")
# sleep(2)
# driver.find_element("id","email").send_keys("arbin@gmail.com")
# sleep(2)
# driver.find_element("id","password").send_keys("sachin@gmail.com")
# sleep(2)
# driver.find_element("id","mobile").send_keys("67858585858")
# sleep(2)
# driver.find_element("id","password").send_keys("Sachin123%")
# sleep(2)
# driver.find_element("xpath","(//h2[@class='main-3'])[2]").click()
# sleep(2)
# driver.find_element("xpath","//i[@class='ico resman-icon resman-icon-check-box']").click()
#
# reg_button=driver.find_element("xpath","//button[text()='Register now']")
#
# if reg_button.is_enabled():
#     reg_button.click()
#     print("registration successful")
# else:
#     print('button is not enabled yet')

# search_box=driver.find_element("xpath","//input[@id='twotabsearchtextbox']")
# sleep(2)
# search_box.send_keys("shoes")
# sleep(2)
# search_box.submit()

# is_selected():
# excellent_radio=driver.find_element("id","pollanswers-1")
# print("before:",excellent_radio.is_selected())
# sleep(2)
# excellent_radio.click()
# print("after:",excellent_radio.is_selected())

# get_attribute():
# search_box=driver.find_element("xpath","//input[@name='search']")
# print("style:",search_box.get_attribute("style"))

from_box=driver.find_element("id","srcinput")
from_box.send_keys("Marathahalli")
sleep(2)
from_box.send_keys(Keys.ARROW_DOWN)
sleep(2)
from_box.send_keys(Keys.ENTER)
sleep(2)
to_box=driver.find_element("id","destinput")
to_box.send_keys("Nizampet")
sleep(2)
to_box.send_keys(Keys.ARROW_DOWN)
sleep(2)
to_box.send_keys(Keys.ENTER)
sleep(2)
driver.find_element("xpath","//button[contains(text(),'Search')]").click()