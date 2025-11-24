import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By
import selenium.webdriver.support.wait as wait
import selenium.webdriver.support.expected_conditions as EC

class Selenium:
    def __init__(self) -> None:
        # Initialization code here
        self.driver = webdriver.Chrome()
        self.wait = wait.WebDriverWait(self.driver, 10)
        self.EC = EC
        
        
    def add_to_Google_Sheets(self , appartments) -> None:
        # try to fill the form each time and submit it
        for appart in appartments:
            
            self.driver.get("https://docs.google.com/forms/d/e/1FAIpQLSdK_8Z2voYz9prtvDSV2pTW6qIoIaFr02TNmsXz8nbDf4A59g/viewform?usp=header")
           
            address_input = self.wait.until(self.EC.presence_of_element_located((By.CSS_SELECTOR , "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(1) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")))
            address_input.send_keys(appart["address"])
           
            price_input = self.wait.until(self.EC.presence_of_element_located((By.CSS_SELECTOR , "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(2) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")))
            price_input.send_keys(appart["price"])
           
            link_input = self.wait.until(self.EC.presence_of_element_located((By.CSS_SELECTOR , "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(3) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")))
            link_input.send_keys(appart["link"])    
            
            submit_button = self.wait.until(self.EC.presence_of_element_located((By.CSS_SELECTOR , "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.ThHDze > div.DE3NNc.CekdCb > div.lRwqcd > div > span")))
            submit_button.click()
            self.wait.until(self.EC.presence_of_element_located((By.XPATH , "/html/body/div[1]/div[2]/div[1]/div/div[4]/a"))).click()
         