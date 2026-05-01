from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from time import sleep

opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
# driver.get("https://blinkit.com/")
# sleep(2)
# driver.maximize_window()
# sleep(3)
obj=ActionChains(driver)

# driver.find_element("name","email").click()
# obj.key_down(Keys.SHIFT).send_keys("sachin").key_up(Keys.SHIFT).perform()
# sleep(2)
# obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()
# obj.key_down(Keys.CONTROL).send_keys('C').key_up(Keys.CONTROL).perform()
# sleep(3)
# driver.find_element("name","pass").click()
# obj.key_down(Keys.CONTROL).send_keys('V').key_up(Keys.CONTROL).perform()
# obj.key_down(Keys.BACKSPACE).key_up(Keys.BACKSPACE).perform()

driver.get("https://www.facebook.com/")
driver.find_element("name","email").click()
sleep(2)
obj.send_keys(Keys.SHIFT,"sachin").perform()