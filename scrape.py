# import requests

# url = "https://quotes.toscrape.com"
# response = requests.get(url)

# print(response.status_code)
# from bs4 import BeautifulSoup
# import requests

# url = "https://quotes.toscrape.com"
# response = requests.get(url)

# soup = BeautifulSoup(response.text, "html.parser")
# quotes = soup.find_all("div", class_="quote")

# print(len(quotes))
# for quote in quotes:
#     text = quote.find("span", class_="text").text
#     author = quote.find("small", class_="author").text

#     print(text)
#     print(author)
#     print("------")
import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

for page in range(1, 11):
    url = f"https://quotes.toscrape.com/page/{page}/"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        # YAHAN ADD KARO
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]
        tags = ", ".join(tags)

        data.append([text, author, tags])

# Loop khatam hone ke baad YAHAN ADD KARO
df = pd.DataFrame(data, columns=["Quote", "Author", "Tags"])

print(df.head())

df.to_csv("quotes.csv", index=False)
