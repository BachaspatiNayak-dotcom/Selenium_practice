from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from time import sleep

opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://www.flipkart.com/")
sleep(2)
driver.maximize_window()
sleep(5)
search_box=driver.find_element("name","q")
search_box.click()
search_box.send_keys("iphone")
sleep(3)
search_box.send_keys(Keys.CONTROL,"a")
sleep(3)
search_box.send_keys(Keys.BACKSPACE)
sleep(4)
# search_box.send_keys("samsung")