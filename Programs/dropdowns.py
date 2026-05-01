from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

driver=Chrome(opts)
# sleep(2)
driver.get("https://flipkart.com")
sleep(2)
driver.maximize_window()
sleep(5)
# country=driver.find_element("id","country")
# ssd=Select(country)
# ssd.select_by_index(4)
# ssd.select_by_value("china")
# ssd.select_by_visible_text("Australia")
# driver.find_element("xpath","//button[@class='btn-close']").click()
# sleep(2)
#
# driver.find_element("xpath","//p[text()='Register Feedback / Grievance']").click()
# sleep(2)
#
# ref_num=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[1]")
# dd1=Select(ref_num)
# dd1.select_by_index(1)
# sleep(2)
#
# psk=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[2]")
# dd2=Select(psk)
# dd2.select_by_value("93")
# sleep(2)
#
# category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[3]")
# dd3=Select(category)
# dd3.select_by_visible_text("Police Related Issues")
# sleep(2)
#
# sub_category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[4]")
# dd4=Select(sub_category)
# dd4.select_by_visible_text("PVR not completed")
# sleep(2)

# dd=driver.find_element("id","cars")
# option=Select(dd)
# sleep(2)
# option.select_by_index(0)
# sleep(2)
# option.select_by_index(1)
# sleep(2)
# option.select_by_index(2)
# sleep(2)
# option.select_by_index(3)
# sleep(2)
# option.deselect_all()
# sleep(2)
# driver.find_element("id","twotabsearchtextbox").send_keys("iphone")
# sleep(2)
# options=driver.find_elements("xpath","//div[@role='row']")
# for ele in options:
#     print(ele.text)

# wait=WebDriverWait(driver,10)
# element=wait.until(ec.element_to_be_clickable(("id","twotabsearchtextbox")))
# element.send_keys("I phone")
#
# options=wait.until(ec.visibility_of_all_elements_located(("xpath","//div[@role='row']")))
# for ele in options:
#     print(ele.text)
# driver.find_element("name","q").send_keys("Virat Kohli")
# sleep(3)
# driver.find_element("xpath","(//li[@class='sbct PZPZlf'])[2]").click

driver.find_element("name","q").send_keys("samsung")
sleep(3)
items=driver.find_elements("xpath","//div[@class='VDtK0l _1psv1ze2u _1psv1ze53 _1psv1ze9x _1psv1ze7o']")

for ele in items:
    print(ele.text)


