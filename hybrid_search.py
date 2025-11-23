from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from scrape_nips import collection

class HybridSearch:
    def __init__(self):
        self.docs = list(collection.find({}))
        if not self.docs:
            raise ValueError("No documents found in MongoDB. Run scrape first!!")

        self.texts = [
            doc['title'] + " " + " ".join(doc.get('authors', []))
            for doc in self.docs
        ]

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.texts)

    def search(self, query, top_k=5):
        query_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(query_vec, self.tfidf_matrix)[0]
        idxs = sims.argsort()[::-1][:top_k]

        results = []
        for i in idxs:
            paper = self.docs[i]
            results.append({
                "title": paper['title'],
                "authors": paper['authors'],
                "link": paper['link'],
                "score": float(sims[i])
            })
        return results
