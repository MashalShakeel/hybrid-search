from hybrid_search import HybridSearch
from scrape_nips import scrape

def run():
    print("Fetching papers from NIPS 2024...")

    # can comment this out if db has data already
    titles, authors = scrape()
    print(f"Scraped {len(titles)} papers.")

    search_engine = HybridSearch()
    print("Hybrid search engine ready!")

    while True:
        query = input("\nEnter your search query (or 'exit' to quit): ").strip()
        if query.lower() == "exit":
            break

        results = search_engine.search(query, top_k=5)
        print(f"\nTop {len(results)} results:\n")
        for i, r in enumerate(results, start=1):
            print(f"{i}. {r['title']}")
            print(f"   Authors: {', '.join(r['authors'])}")
            print(f"   Link: {r['link']}")
            print(f"   Score: {r['score']:.4f}\n")

if __name__ == "__main__":
    run()
