from selenium.webdriver import Chrome, ChromeOptions

opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

# cart=int(input('enter no.of products:'))

driver=Chrome(opts)
sleep(2)
driver.get("https://redbus.com/")
sleep(2)
driver.maximize_window()
sleep(2)

# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[1]/input[1]").send_keys("Sachin")
# sleep(2)
# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[1]/input[2]").send_keys("abc@gmail.com")
# sleep(2)
# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[1]/input[3]").send_keys("78578")
# sleep(2)
# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[2]/textarea").send_keys("Bhilai")
# sleep(2)
# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[3]/div[1]/input").click()
# sleep(2)
# driver.find_element("xpath","/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[1]/div[1]/div/div/div/div/div[2]/div[4]/div[1]/input").click()
# sleep(2)

# driver.find_element("xpath","//input[@name='name']").send_keys("Sachin")
# sleep(2)
# driver.find_element("xpath","//input[@type='email']").send_keys("Sachin@gmail.com")
# sleep(2)
# driver.find_element("xpath","//input[@type='password']").send_keys("Sachin@gmail.com")
# sleep(2)
# a=driver.find_element("xpath","//p[text()='Scenarios']")
# print(a.text)
# driver.find_element("xpath","//button[text()='Register']").click()

# driver.find_element("xpath","//input[@name='search_query']").send_keys('Virat Kohli')
# sleep(2)
# driver.find_element("xpath","//button[@aria-label='Search']").click()
# sleep(2)
# driver.find_element("xpath","//a[@id='video-title']").click()
# sleep(2)


# driver.find_element("xpath","//a[text()='Books ']").click()

# driver.find_element("xpath","(//h3[text()='Project Hail Mary'])[1]/../../../..//span[@class='ipc-rating-star--rating']").click()

# driver.find_element('xpath',"/div[text()='Apple iPhone 16 (Black, 128 GB)']/../..//div[@class='hZ3P6w DeU9vF']")
# driver.find_element("xpath", "//button[text()='Detect my location']").click()
# sleep(6)
# driver.find_element("xpath","//div[@class='SearchBar__AnimationWrapper-sc-16lps2d-1 iJnYYS']").click()
# sleep(3)
# driver.find_element("xpath","//input[@placeholder='Search for atta dal and more']").send_keys('milk')
# sleep(3)
# driver.find_element("xpath","//div[text()='Nandini Toned Milk']/ancestor::div[@class='tw-flex tw-w-full tw-flex-col']/descendant::div[text()='ADD']").click()
#
# for i in range(cart-1):
#     sleep(2)
#     driver.find_element("xpath","//span[@class='icon-plus tw-inline-flex tw-mr-2 tw-font-extrabold']").click()
# sleep(2)
# driver.find_element("xpath","//div[@class='CartButton__Button-sc-1fuy2nj-5 gRSsdk']").click()
# sleep(2)
# driver.find_element("xpath","//div[text()='Login to Proceed']").click()
driver.find_element("xpath","//input[@class='sc-jlyJG kxRJeL']").send_keys('Marathahalli')
sleep(2)
driver.find_element("xpath","//")
# driver.find_element("xpath","//div[text()='LVP Travels']/ancestor::div[@class='busTitleWrapper___d25258 busTitle___80ddba']/preceding-sibling::div[@class='timeAndSeatsWrapper___dd20c8 timeSeats___d5433c']/descendant::p[text()='20:30']/ancestor::li[contains(@class,'tupleWrapper___c5ee06 undefined')]/descendant::button[text()='View seats']").click()
