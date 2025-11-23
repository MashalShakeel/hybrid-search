**Mashal Shakeel**  
**FA23-BCS-187**  
**Lab task 2**

---

# Hybrid Search
In this lab task i have implemented a hybrid search engine for NIPS 2024 papers. It allows users to search for papers based on title, authors, or keywords.
The system uses:
- Requests & BeautifulSoup to scrape paper data from the NIPS 2024 website
- MongoDB to store and fetch paper details
- Scikit-learn TF-IDF for text vectorization
- Cosine similarity (NumPy) for ranking search results

## Features
- Scrape NIPS 2024 papers (title, authors, link) and store in MongoDB.
- Query by keywords, author names, or partial titles.
- Returns Top-K most relevant papers with title, authors, link, and similarity score. I have returned top 5.
- Works even if the database already contains scraped papers (avoids re-scraping).

## Project Structure

hybrid-search/

│

├─ main.py 

├─ scrape_nips.py 

├─ hybrid_search.py

└─ README.md

## How to Run
### 1. Install dependencies:
```commandline
pip install requests beautifulsoup4 pymongo numpy scikit-learn
```

If you already have pymongo installed, pls **MAKE SURE** it is updated:
```commandline
pip install --upgrade pymongo
```

### 2. Start MongoDB 
Make sure it’s running locally

### 2.1. (Optional) Scrape and save papers to the database:
Otherwise scraping will be done automatically in `main.py` (main will run scraping script every time it is run)
```commandline
python scrape_nips.py
```

### 4. Run the hybrid search program:
You can comment out call to scraping to save time, after running scrape script once.
```commandline
python nips_main.py
```

### 5. Follow the prompts:
- Enter a search query (keywords, author names, or part of the title).
- Top-K (5 here)relevant papers will be displayed with title, authors, link, and similarity score.

## Notes
- Papers are stored and retrieved from MongoDB to avoid re-scraping every run. As i mentioned earlier you can comment out scraping from main after >1 runs to save time.
- No duplicates in MondoDB
- The first run of the search program builds the TF-IDF index automatically.
- The search engine can handle queries by partial title, keywords, or author name.

## Search Results Analysis (Sample Output)
**(Query by partial title)**

Query: Graph to Visual and Textual Integration

Top-5 Results

GITA: Graph to Visual and Textual Integration for Vision-Language Graph Reasoning
Authors: Yanbin Wei, Shuai Fu, Weisen Jiang, Zejian Zhang, Zhixiong Zeng, Qi Wu, James T. Kwok, Yu Zhang
Link: https://papers.nips.cc/paper_files/paper/2024/hash/00295cede6e1600d344b5cd6d9fd4640-Abstract-Conference.html

Score: 0.4479

GraphVis: Boosting LLMs with Visual Knowledge Graph Integration
Authors: Yihe Deng, Chenchen Ye, Zijie Huang, Mingyu Derek Ma, Yiwen Kou, Wei Wang
Link: https://papers.nips.cc/paper_files/paper/2024/hash/7cb04f510593c9ba30da398f5e0a7e7b-Abstract-Conference.html

Score: 0.2798

G-Retriever: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering
Authors: Xiaoxin He, Yijun Tian, Yifei Sun, Nitesh V. Chawla, Thomas Laurent, Yann LeCun, Xavier Bresson, Bryan Hooi
Link: https://papers.nips.cc/paper_files/paper/2024/hash/efaf1c9726648c8ba363a5c927440529-Abstract-Conference.html

Score: 0.1766

Exploring Consistency in Graph Representations: from Graph Kernels to Graph Neural Networks
Authors: Xuyuan Liu, Yinghao Cai, Qihui Yang, Yujun Yan
Link: https://papers.nips.cc/paper_files/paper/2024/hash/f631e778fd3c1b871e9e3a94369335e9-Abstract-Conference.html

Score: 0.1747

Textual Training for the Hassle-Free Removal of Unwanted Visual Data: Case Studies on OOD and Hateful Image Detection
Authors: Saehyung Lee, Jisoo Mok, Sangha Park, Yongho Shin, Dahuin Jung, Sungroh Yoon
Link: https://papers.nips.cc/paper_files/paper/2024/hash/e2c054ffc0467962d3fd3b2f17df910c-Abstract-Conference.html

Score: 0.1725