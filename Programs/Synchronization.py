from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from time import sleep

opts= ChromeOptions()
opts.add_experimental_option('detach', True)

driver=Chrome(opts)
# driver.get("https://www.shoppersstack.com/")
# sleep(5)
# driver.maximize_window()
# sleep(3)
# obj=ActionChains(driver)

# STATIC WAIT/FIXED WAIT
# driver.find_element("id","loginBtn").click()
# sleep(2)
# driver.find_element("id","Email").send_keys("sachin@gmail.com")
# sleep(2)
# driver.find_element("id","Password").send_keys("sachin")
# sleep(2)
# driver.find_element("xpath","//span[text()='Login']").click()


# IMPLICIT WAIT
# driver.implicitly_wait(1000)
# driver.get("https://www.shoppersstack.com/")
# driver.find_element("id","loginBtn").click()
# driver.find_element("id","Email").send_keys("sachin@gmail.com")
# driver.find_element("id","Password").send_keys("sachin")
# driver.find_element("xpath","//span[text()='Login']").click()

# driver.implicitly_wait(50)
# driver.get("https://www.shoppersstack.com/products_page/87")
# driver.find_element("id","Check Delivery").send_keys("7856")
# driver.find_element("id","Check").click()

# EXPLICIT WAIT
driver.implicitly_wait(50)
driver.get("https://www.shoppersstack.com/products_page/87")
driver.find_element("id","Check Delivery").send_keys("652111")
a=driver.find_element("id","Check")
ob=WebDriverWait(driver,1200,poll_frequency=1)
ob.until(ec.element_to_be_clickable(a))
a.click()
sleep(4)
driver.quit()
