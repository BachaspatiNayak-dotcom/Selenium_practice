# from selenium.webdriver import Edge,EdgeOptions,Chrome,ChromeOptions
# opts=EdgeOptions()
# opts1=ChromeOptions()
# opts.add_experimental_option('detach',True)
# opts1.add_experimental_option('detach',True)

# print('available browsers are 1.Chrome \n2.Edge \n3.Firefox')
# choice=int(input('enter your choice:'))
#
# if choice==1:
#     Chrome(opts1)
# elif choice==3:
#     Firefox()
# elif choice==2:
#     Edge(opts)
# else:
#     print('invalid input')
# from time import sleep
from selenium.webdriver import Chrome, ChromeOptions

opts= ChromeOptions()
opts.add_experimental_option('detach', True)
from time import sleep

print('Available websites are:\n1.Amazon\n2.Flipkart\n3.Myntra')
choice = int(input('What is your choice?? '))

c=Chrome()
if choice == 1:
    c.get("https://www.amazon.com")
    sleep(5)
elif choice == 2:
    c.get("https://www.flipkart.com")
    sleep(5)
elif choice == 3:
    c.get("https://www.Myntra.com")
    c.maximize_window()
    sleep(5)
else:
    print('Invalid choice')

