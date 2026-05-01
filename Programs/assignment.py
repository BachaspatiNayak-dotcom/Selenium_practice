from selenium.webdriver import Chrome, ChromeOptions

opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

driver=Chrome(opts)


# QUESTION 1
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# sleep(3)
# driver.maximize_window()
# sleep(3)
# driver.find_element("css selector","input[name='username']").send_keys("Sachin")
# sleep(2)
# driver.find_element("css selector","input[name='password']").send_keys("Sachin")
# sleep(2)
# driver.find_element("css selector","button[type='submit']").click()

# QUESTION 2
# driver.get("https://www.saucedemo.com/")
# # sleep(3)
# # driver.maximize_window()
# # sleep(3)
# # driver.find_element("css selector","#user-name").send_keys("Sachin")
# # sleep(2)
# # driver.find_element("css selector","#password").send_keys("Sachin")
# # sleep(2)
# # driver.find_element("css selector","input[value='Login']").click()

# QUESTION3
# driver.get("https://demoapps.qspiders.com/ui?scenario=1")
# sleep(3)
# driver.maximize_window()
# sleep(3)
# driver.find_element("css selector", "#name").send_keys("Sachin")
# sleep(2)
# driver.find_element("css selector", "#email").send_keys("Sachin@gmail.com")
# sleep(2)
# driver.find_element("css selector", "#password").send_keys("sachin")
# sleep(2)
# driver.find_element("css selector", "button[type='submit']").click()

# ASSIGNMENT 2

# QUESTION 1
# driver.get("https://amazon.com")
# sleep(2)
# V1=driver.find_element("xpath","//span[text()='All']")
# print(V1.text)
# V2=driver.find_element("xpath","//a[contains(text(),'Today')]")
# print(V2.text)
# V3=driver.find_element("xpath","//a[contains(text(),'Gift')]")
# print(V3.text)
# V4=driver.find_element("xpath","//a[contains(text(),'Sell')]")
# print(V4.text)
# V5=driver.find_element("xpath","//a[contains(text(),'Registry')]")
# print(V5.text)
# V6=driver.find_element("xpath","//a[contains(text(),'Prime')]")
# print(V6.text)
# V7=driver.find_element("xpath","//a[contains(text(),'Customer')]")
# print(V7.text)

# QUESTION 2
# driver.get('https://www.imdb.com/chart/top/')
# sleep(5)
# Movie_names=driver.find_elements("tag name","h3")
# count=0
# for movie in Movie_names:
#         print(movie.text)
#         count+=1
#         if count==10:
#            break

# QUESTION 3
# driver.get('https://www.amazon.com/')
# sleep(3)
# images=driver.find_elements("tag name","img")
# sleep(3)
# print(len(images))

# QUESTION 4
driver.get('https://demoqa.com/select-menu')
sleep(3)
driver.find_element("xpath","(//div[@class='css-1xc3v61-indicatorContainer'])[1]").click()
sleep(2)

# QUESTION 5
# driver.get('https://www.amazon.com/')
# sleep(3)
# anchor_tags=driver.find_elements("tag name","a")
# sleep(3)
# for tags in anchor_tags:
#     print(tags.text)

# QUESTION 8
# driver.get('https://www.w3schools.com/html/tryit.asp?filename=tryhtml_iframe')
# value=driver.find_element("tag name","h2")
# print(value.text)

# QUESTION 10
# driver.get(' https://demowebshop.tricentis.com')
# sleep(2)
# driver.find_element('xpath',"(//a[contains(text(),'Books')])[3]").click()
# sleep(2)
# driver.find_element('xpath',"(//input[@type='button'])[2]").click()
# sleep(2)
# driver.find_element('xpath',"(//input[@type='button'])[3]").click()
# sleep(5)
# driver.find_element('xpath',"//span[contains(text(),'Shopping')]").click()
# sleep(2)
# driver.quit()

# QUESTION 1
driver.get('https://amazon.com')
sleep(3)
driver.find_element('xpath',"(//a[@role='button'])[2]").click()
sleep(3)
categories=driver.find_elements('xpath',"//a[@class='hmenu-item']")
count=0
for i in categories:
    print(i.text)
    count+=1
    if count==37:
        break
driver.quit()










