from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from time import sleep

opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://blinkit.com/")
sleep(2)
driver.maximize_window()
sleep(3)
driver.find_element("xpath","//button[text()='Detect my location']").click()
sleep(4)
driver.find_element("xpath","//div[@class='SearchBar__AnimationWrapper-sc-16lps2d-1 iJnYYS']").click()
sleep(2)
driver.find_element("xpath","//input[@placeholder='Search for atta dal and more']").send_keys("milk")
sleep(5)
driver.find_element("xpath","//div[text()='Nandini Toned Milk']/ancestor::div[@class='tw-flex tw-w-full tw-flex-col']/descendant::div[text()='ADD']").click()


# driver.close()

# driver.find_element("xpath","")