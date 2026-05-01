from selenium.webdriver import Chrome, ChromeOptions

opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

driver=Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
sleep(3)
driver.maximize_window()
sleep(3)

# driver.find_element("id","name").send_keys("Anandita Singh")
# print('name entered')
# sleep(3)
#
# driver.find_element("id","email").send_keys("Anandita Singh@gmail.com")
# print("email entered")
# sleep(3)
#
# driver.find_element("id","phone").send_keys("7978094156")
# print("phone number entered")
#
# driver.find_element("id","textarea").send_keys("Bhilai,UP")
# print("Adress entered")
#
# driver.find_element("id","male").click()
# print('box checked')
# sleep(3)
#
# driver.find_element("id","sunday").click()
# print('box checked')
# sleep(3)

# driver.find_element("class name","form-control").send_keys("Sachin")
# print("value entered")

# driver.find_element("name","firstname").send_keys("Anandita")
# print("value entered")
# sleep(3)
# driver.find_element("name","lastname").send_keys("Singh")
# print("value entered")
# sleep(3)
# driver.find_element("name","sex").click()
# print("clicked")
# sleep(3)
# driver.find_element("name","exp").click()
# print("clicked")
# sleep(3)
# driver.find_element("id","datepicker").send_keys("14-09-2000")
# print("value entered")
# sleep(3)
# driver.find_element("id","profession-1").click()
# print("clicked")
# sleep(3)
# driver.find_element("id","tool-0").click()
# print("clicked")
# sleep(3)

# driver.find_element("tag name","input").send_keys("Neha Bhasin")
# sleep(3)

# FIND-ELEMENTS METHOD

# driver.find_elements("link text","Dips").click() #link text=visible text
# sleep(3)
# for ele in elements:
#     print(ele.text)
# driver.quit()

# driver.find_element("partial link text","Contact").click()

# driver.find_element("css selector","#name").send_keys("Anandita")
# sleep(2)
# driver.find_element("css selector","#email").send_keys("andy@gmail.com")
# sleep(2)
# driver.find_element("css selector","#phone").send_keys("7978094156")

# driver.find_element("css selector",".sc-fzokOt.kZxSHn").send_keys("7978094156")


# driver.find_element("css selector","input").send_keys("Sachin")

# TAGNAME WITH ATTRIBUTE

# driver.find_element("css selector","input[placeholder='Mobile Number']").send_keys("7978094156")

# driver.find_element("css selector","input[id='gender-male']").click()
# sleep(2)
# driver.find_element("css selector","input[id='FirstName']").send_keys("Anandita")
# sleep(2)
# driver.find_element("css selector","input[id='LastName']").send_keys("Singh")
# sleep(2)
# driver.find_element("css selector","input[id='Email']").send_keys("Anandita@gmail.com")
# sleep(2)
# driver.find_element("css selector","input[id='Password']").send_keys("Anandita")
# sleep(2)
# driver.find_element("css selector","input[id='ConfirmPassword']").send_keys("Anandita")
# sleep(2)
# driver.find_element("css selector","input[id='register-button']").click()


# driver.find_element("css selector","input[id='FirstName'][name='FirstName']").send_keys("Anandita")

# driver.find_element("css selector","input[type='text'][name='email']").send_keys("678685858")
# sleep(2)
# driver.find_element("css selector","input[type='password'][name='pass']").send_keys("Anandita")
# sleep(2)
# driver.find_element("css selector","div[aria-label='Log in'][role='button']").click()



