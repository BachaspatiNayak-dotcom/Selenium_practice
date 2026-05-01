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
driver.get("https://www.shoppersstack.com/")
sleep(2)
driver.maximize_window()
sleep(3)
obj=ActionChains(driver)
# gmail=driver.find_element("xpath","//a[text()='Gmail']")
# img=driver.find_element("xpath","//a[text()='Images']")
# sleep(3)
# obj.click(gmail)
# obj.perform()
# o1=driver.find_element("xpath","//option[text()='Ant-Man']")
# o2=driver.find_element("xpath","//option[text()='Aquaman']")
# o3=driver.find_element("xpath","//option[text()='The Avengers']")
# o4=driver.find_element("xpath","//option[text()='Batman']")
# obj.key_down(Keys.CONTROL).click(o1).click(o2).click(o3).click(o4).key_up(Keys.CONTROL).perform()

# print(obj.key_down(Keys.CONTROL))

# context_click() for right click action

# btn=driver.find_element("xpath","//span[text()='right click me']")
# obj.context_click(btn).perform()
# print('Button is clicked')

# move_to_element method() for hover action

# a=driver.find_element("xpath","//span[contains(text(),'Account & Lists')]")
# obj.move_to_element(a).perform()

# more=driver.find_element("xpath","(//span[text()='More'])[1]")
# obj.move_to_element(more).perform()

# driver.find_element("id","userName").send_keys("Sachin")
# sleep(2)
# driver.find_element("id","password").send_keys("Sachin")
# sleep(2)

# click_and_hold(),pause() and release() method
# driver.find_element("id","password").send_keys("sachin")
# a=driver.find_element("xpath","//img[@class='ng-star-inserted']")
# # b=driver.find_element("xpath","//img[@class='ng-star-inserted']")
# obj.click_and_hold(a).pause(5).perform()
# b=driver.find_element("xpath","//img[@class='ng-star-inserted']")
# obj.release(b).perform()

# obj.click_and_hold(a).perform()
# sleep(5)
# obj.release().perform()

# drag_and_drop method

# source=driver.find_element("id","draggable")
# des=driver.find_element("id","droppable")
# obj.drag_and_drop(source,des).perform()

# source=driver.find_element("id","draggable")
# des=driver.find_element("id","droppable")
# obj.drag_and_drop(source,des).perform()

# send_keys method of ActionChains Class

# driver.find_element("id","twotabsearchtextbox").click()
# sleep(2)
# obj.send_keys("iphone").perform()

# driver.find_element("name","q").click()
# sleep(2)
# obj.send_keys("iphone").perform()

# send_keys_to_element method

# search_box=driver.find_element("id","twotabsearchtextbox")
# sleep(2)
# obj.send_keys_to_element(search_box,"iphone").perform()

# search_box=driver.find_element("xpath","//input[@placeholder='Search for products, brands and more']")
# sleep(2)
# obj.send_keys_to_element(search_box,"saree").perform()

# scroll_to_element method

# sell=driver.find_element("xpath","//a[text()='Sell products on Amazon']")
# sleep(2)
# obj.scroll_to_element(sell).perform()

# driver.find_element("name","email").click()
# sleep(2)
# obj.key_down(Keys.SHIFT).send_keys("sachin").key_up(Keys.SHIFT).perform()
# sleep(2)
# driver.find_element("name","pass").click()
# obj.send_keys("sachin123%").perform()
# obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).key_down(Keys.CONTROL).send_keys('C').perform()
# sleep(2)
# driver.find_element("name","pass").click()
# obj.key_down(Keys.CONTROL).send_keys('V').perform()
# obj.key_up(Keys.CONTROL).perform()
# sleep(4)
# obj.key_down(Keys.ARROW_DOWN).key_up(Keys.ARROW_DOWN).perform()
# sleep(2)
# obj.key_up(Keys.ARROW_DOWN).perform()

# CLEARING THE INPUT FIELD IN ONE GO

# driver.find_element("name","email").click()
# sleep(2)
# obj.key_down(Keys.SHIFT).send_keys("sachin").key_up(Keys.SHIFT).perform()
# sleep(2)
# obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()
# sleep(2)
# obj.key_down(Keys.BACKSPACE).key_up(Keys.BACKSPACE).perform()
# sleep(2)

# IFRAMES

# a=driver.find_element("name","employeetable")
# driver.switch_to.frame("employeetable")
# driver.find_element("id","nameInput").send_keys("Sachin")
# sleep(2)
# driver.switch_to.parent_frame()
# driver.switch_to.frame("popuppage")
# sleep(3)
# driver.find_element("xpath","//button[text()='Alert Box']").click()
# sleep(5)
# driver.switch_to.parent_frame()
# driver.switch_to.frame("registeruser")
# driver.find_element("id","vfb-5").send_keys("Sachin@gmail.com")

# SYNCHRONIZATION

driver.find_element("id","loginBtn").click()
sleep(2)
driver.find_element("id","Email").send_keys("sachin@gmail.com")
sleep(2)
driver.find_element("id","Password").send_keys("sachin")
sleep(2)
driver.find_element("xpath","//span[text()='Login']").click()

