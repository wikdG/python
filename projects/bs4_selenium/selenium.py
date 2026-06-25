from selenium import webdriver
from selenium.webdriver.common.by import  By

def selenium(url):
    ## Keep Chrome browser open after program finishes,
    # chrome_options = webdriver.ChromeOptions()
    # chrome_options.add_experimental_option('detach',True)
    #driver = webdriver.Chrome(options=chrome_options)
    driver = webdriver.Chrome()

    driver.get(f"{url}")

    as_list = driver.find_elements(By.CSS_SELECTOR, ".table-condensed tr")
    the_list = []
    for a in as_list:
        the_list.append(a.text)

    print(the_list)
    # Close tab when program finishes
    #driver.close()
    # Quit browser when program finishes
    driver.quit()

if __name__ == '__main__':
    selenium("https://www.url.com/")

