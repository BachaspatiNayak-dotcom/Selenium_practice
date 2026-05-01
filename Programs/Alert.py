from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import Edge, EdgeOptions
from time import sleep

opts= ChromeOptions()
# opts= EdgeOptions()
opts.add_experimental_option('detach', True)
# opts.add_argument("--disable-notifications")
# opts.add_argument("--incognito")
# opts.add_argument("--start-maximized")
driver=Chrome(opts)
# driver=Edge(opts)
driver.get("https://naukri.com/")
sleep(5)
driver.maximize_window()
sleep(3)
# driver.find_element("id","alertBtn").click()
# sleep(2)
# a=driver.switch_to.alert
# a.accept()
# sleep(3)

# CONFIRMATION ALERT(CLICKING ON OK)
# driver.find_element("id","confirmBtn").click()
# sleep(2)
# a=driver.switch_to.alert
# a.accept() #this will click on ok
# sleep(3)
#
# driver.find_element("id","promptBtn").click()
# alert=driver.switch_to.alert
# msg=''

# driver.find_element("xpath","//button[text()='Login']").click()
# sleep(3)
# driver.find_element("name","email").send_keys("sachin@gmail.com")

# driver.find_element("xpath","//a[text()='Log in']").click()
# sleep(5)
# driver.switch_to.frame("auth-login-ui")
# sleep(2)
# driver.find_element("xpath","//input[@placeholder='Phone']").send_keys("7978094156")
# sleep(2)
# driver.find_element("xpath","//span[text()='Send One Time Password']").click()
# sleep(4)
# msg='123456'
# boxes=driver.find_elements("xpath","//input[@class='sc-hp56s6-1 jODXry']")
# for i in range(len(boxes)):
#     boxes[i].send_keys(msg[i])
#     sleep(2)

# driver.implicitly_wait(10)
# upload_btn=driver.find_element("id","singleFileInput")
# file=r"C:\Users\sachin\Pictures\lion-quotes-wqj5vc03txpn6j4h.jpg"
# upload_btn.send_keys(file)
# print("file uploaded successfully")