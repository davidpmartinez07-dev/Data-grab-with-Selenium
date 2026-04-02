from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd



fecha=time.strftime("%Y-%m-%d-%H%M")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))



tecnicians = [
    "ML25090388",
    "ML25100132",
    "ML25100107",
    "ML25090130",
    "ML25080107",
    "ML25060103",
    "ML25080223",
    "ML25080196",
    "ML25080231",
    "ML25030046",
]

tecnicians2 = [
    "ML25030094",
    "ML25060064",
    "ML25080109",
    "ML25030047",
    "ML21120038",
    "ML25050420",
    "ML25100134",
    "ML25060104",
    "ML25080230",
    "ML25070040", 
]



use_get_method=True


# Setup WebDriver and log in into MIC 
def login_page(ml,psw):
    url = "https://mic-556.wmx.wistron/Portal/Login.aspx"
    global use_get_method

    if use_get_method:
        driver.get(url)
        driver.implicitly_wait(10)  # Wait up to 10 seconds for elements.
    else:
        driver.execute_script(f"window.open('{url}', '_blank');")
        # Switch to the newly opened tab
        driver.switch_to.window(driver.window_handles[-1])

    use_get_method = not use_get_method

#Input Log in information
    username_field = driver.find_element(By.ID, "UserIdText")
    username_field.send_keys(f"{ml}")
#Input psw Information
    psw_field = driver.find_element(By.ID, "PasswordText")
    psw_field.send_keys(f"{psw}")
#Click Log in button
    login_button = driver.find_element(By.ID, "LoginButton")
    login_button.click()

#To move around the Menu frame of MIC page ah ref elements
def Menu(name):
    driver.switch_to.frame("MainMenu")
    menu_option_picked = driver.find_element(By.XPATH, f"//a[normalize-space()='{name}']")
    driver.execute_script("arguments[0].click();", menu_option_picked)
    driver.switch_to.default_content()

#To move around the submenu frame of MIC page
def SubMenu(submenu_name):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.frame_to_be_available_and_switch_to_it((By.NAME, "SubMenu")))
    basic_reports_span = wait.until(EC.presence_of_element_located((By.XPATH, f"//span[@title='{submenu_name}']")))
    driver.execute_script("arguments[0].click();", basic_reports_span)
    driver.switch_to.default_content()


def SubMenuOption(subsubmenu_name):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.frame_to_be_available_and_switch_to_it((By.NAME, "SubMenu")))
    submenu_option_picked = driver.find_element(By.XPATH, f"//a[normalize-space()='{subsubmenu_name}']")
    driver.execute_script("arguments[0].click();", submenu_option_picked)
    driver.switch_to.default_content()

def GetLineOuput(opcion):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.frame_to_be_available_and_switch_to_it((By.NAME, "Content")))
    mfgtype = driver.find_element(By.ID, "lstFltMFGTYPE")
    mfgtype_dropdown = Select(mfgtype)
    mfgtype_dropdown.select_by_value("FA")
    #Select Multiple Criteria in Repair Option
    repairer=driver.find_element(By.ID,"cmdFltRepairerOption")
    repairer.click()
    #For to pick up every tecnician in the line
    if opcion==1:
        for tec in tecnicians:
            repairer_src=driver.find_element(By.ID, "lstFltRepairerSrc")
            repairer_dropdown=Select(repairer_src)
            repairer_dropdown.select_by_value(tec)
            repairer_src.send_keys(Keys.ENTER)
            time.sleep(0.05)
    else:
         for tec in tecnicians2:
            repairer_src=driver.find_element(By.ID, "lstFltRepairerSrc")
            repairer_dropdown=Select(repairer_src)
            repairer_dropdown.select_by_value(tec)
            repairer_src.send_keys(Keys.ENTER)
            time.sleep(0.05)

    #Click query button 
    query=driver.find_element(By.ID,"cmdQuery")
    query.click()
    
    #Extrac table HTML using selenium
    #table = WebDriverWait(driver, 10).until(
     #   EC.presence_of_element_located((By.ID, "grdSummary")))

    # Extract table information and turn into dataframe
    #table_html = table.get_attribute("outerHTML")
    #df = pd.read_html(table_html, flavor="lxml",header=0)[0]
    #df.to_csv(f"C:/Users/ML25100198/OneDrive - Wistron Corporation/Documents/Python/Ouput_Tecnicos/data{opcion} {fecha}.csv")
    




def main():
    #Ouput for Line A tecnicians

    for i in range (1,3):
        login_page("ML25100198","slvdq11D26")
        Menu("MFG Information")
        SubMenu("Customized Report")
        SubMenu("FAE Reports")
        SubMenuOption("Repairer Success Rate Report")
        GetLineOuput(i)
        time.sleep(1)

   
    input("Presione Enter para cerrar las tabs: ")
   
# Close the browser after the delay
    driver.quit()

if __name__ == "__main__":
    main()




