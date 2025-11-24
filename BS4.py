import bs4
import requests
class BS4:
    def __init__(self) -> None:
        # Initialization code here
        html_content = requests.get("https://appbrewery.github.io/Zillow-Clone/").text
        self.soup = bs4.BeautifulSoup(html_content, "html.parser")
    
    def find(self) -> None:
        # get all the apparments in a list 
        html_appartments = self.soup.find_all(name="li", class_="ListItem-c11n-8-84-3-StyledListCardWrapper")
        list_appartments = []
        for appart in html_appartments:
            price = appart.find(name="span" , class_="PropertyCardWrapper__StyledPriceLine").text.split("+")[0]
            address = appart.find(name="address").text
            link = appart.find(name="a", class_="StyledPropertyCardDataArea-anchor")["href"]
            list_appartments.append({
                "price": price,
                "address": address,
                "link": link
            })
        return list_appartments
   