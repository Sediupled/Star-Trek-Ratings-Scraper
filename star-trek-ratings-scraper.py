import requests
from bs4 import BeautifulSoup
import re

file_path = "A:\\scraped_data\\star-treks-rating.txt"
episodes_ratings = []
season_counter = 0

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.12; rv:55.0) Gecko/20100101 Firefox/55.0',
}

href_matchers = ["http://www.letswatchstartrek.com/2012", 
	"http://www.letswatchstartrek.com/2013", 
	"http://www.letswatchstartrek.com/2014"]

def link_matcher(link_href):
	for i in href_matchers:
		if i in link_href:
			return True

def get_episode(soup, heading):

	global episodes_ratings

	e_name = heading.a.get_text()
	rating = heading.a.next_sibling
	rating_put = re.findall(r'Rating:\s*([0-5])\b', rating)
	
	episodes_ratings.append((season_counter, e_name, int(rating_put[0])))
def get_seasons(soup):

	global season_counter

	for heading in soup.find_all("strong"):
		text = heading.get_text()
		if "Season" in text:
			print(text)
			season_counter+=1
		else:
			get_episode(soup, heading)


		

def ratings_scrape():

	url = "https://www.letswatchstartrek.com/tos-episode-guide/"
	response = requests.get(url, headers = headers)
	soup = BeautifulSoup(response.text, 'html.parser')
	get_seasons(soup)


	
print(episodes_ratings)
ratings_scrape()
print(episodes_ratings)

with open(file_path, "w") as f:
	for i in episodes_ratings:	
		f.write(f"{str(i)}\n")

print("------------done------------")


