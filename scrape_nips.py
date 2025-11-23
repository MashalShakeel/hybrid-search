import requests
from bs4 import BeautifulSoup
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "nips_db"
COLLECTION_NAME = "papers"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

def save_paper(title, authors, link):
    doc = {
        "title": title,
        "authors": authors,
        "link": link
    }
    # upsertingg based on title to avoid duplicates
    collection.update_one({"title": title}, {"$set": doc}, upsert=True)

def scrape():
    base_url = "https://papers.nips.cc"
    url = f"{base_url}/paper_files/paper/2024"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            " AppleWebKit/537.36 (KHTML, like Gecko)"
            " Chrome/129.0.0.0 Safari/537.36"
        )
    }

    r = requests.get(url, headers=headers)
    if r.status_code != 200:
        print(f"Failed to fetch page, status code: {r.status_code}")
        return [], []

    soup = BeautifulSoup(r.text, "html.parser")

    ul = soup.find("ul", class_="paper-list")
    if not ul:
        print("ERROR: Could not find paper list UL")
        return [], []

    titles = []
    authors = []

    for li in ul.find_all("li", recursive=False):
        a_tag = li.find("a")
        if not a_tag or not a_tag.get_text(strip=True):
            continue
        title = a_tag.get_text(strip=True)
        link = base_url + a_tag["href"]  # full URL to paper page

        # Authors are in the remaining text
        text = li.get_text(separator="\n", strip=True).split("\n")
        author_list = []
        if len(text) >= 2:
            author_line = text[1].strip()
            author_list = [a.strip() for a in author_line.split(",") if a.strip()]

        titles.append(title)
        authors.append(author_list)

        # Save to MongoDB
        save_paper(title, author_list, link)

    return titles, authors

# can scarpe manualy. or auto in main.
if __name__ == "__main__":
    t, a = scrape()
    print("Titles:", len(t))
    print("Authors:", len(a))
    print("\nSample titles:", t[:5])
    print("\nSample authors:", a[:5])
    print("\nAll data saved to MongoDB nips_db.papers ✅")
