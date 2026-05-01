from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.keys import Keys
from time import sleep

opts=ChromeOptions()
opts.add_experimental_option('detach',True)
driver=Chrome(opts)

driver.get("https://testautomationpractice.blogspot.com/")
sleep(2)
dropdown=driver.find_element("id","country")
dropdown.click()
sleep(2)
dropdown.send_keys(Keys.ARROW_DOWN)
sleep(2)
dropdown.send_keys(Keys.ENTER)