import BS4
import Selenium

def main():
    
    bs4_instance = BS4.BS4()
    appartments =bs4_instance.find()
    Selenium_instance = Selenium.Selenium()
    Selenium_instance.add_to_Google_Sheets(appartments) 

main()