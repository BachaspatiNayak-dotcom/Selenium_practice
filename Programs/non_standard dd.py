from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

driver=Chrome(opts)
# sleep(2)
driver.get("https://www.qaplayground.com/practice/dropdowns")
sleep(2)
driver.maximize_window()
sleep(5)
# driver.find_element("xpath","//div[@class='css-19bb58m']").click()
# sleep(2)
# driver.find_element("xpath","//div[text()='A root option']").click()
# sleep(2)
# driver.find_element("xpath","(//div[@class='css-19bb58m'])[2]").click()
# sleep(2)
# driver.find_element("xpath","//div[text()='Mrs.']").click()

driver.find_element("id","dropdown-fruit").click()
sleep(2)
driver.find_element("xpath","//span[text()='Apple']").click()
sleep(2)
driver.find_element("id","dropdown-country").click()
sleep(2)
driver.find_element("xpath","//span[text()='UK']").click()
sleep(2)
driver.find_element("id","dropdown-language").click()
sleep(2)
driver.find_element("xpath","//span[text()='JavaScript']").click()