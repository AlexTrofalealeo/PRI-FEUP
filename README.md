# PRI (Processamento e Recuperação de Informação) 2024/2025

> This repository contains the practical assignments for the **`Information Processing and Retrieval (PRI)`** course in the **`Master's in Informatics and Computing Engineering (MEIC)`** at **`FEUP (Faculdade de Engenharia da Universidade do Porto)`**, academic year 2024/2025.

## Project Overview

**MovieHub** is a complete information retrieval system built around a movie dataset, developed as a group project (2 members, expected 4) across three milestones: data collection, cleaning, transformation, aggregation and analysis (M1); a Solr-based search engine with boosted ranking (M2); and semantic search using embeddings with a modern web UI (M3).

**Pipeline:** Data Collection & Cleaning (M1) → Solr Keyword Search with Boosted Ranking (M2) → Semantic Vector Search with React UI (M3)

**Technologies:** Python (pandas, requests, BeautifulSoup, sentence-transformers), Apache Solr (Docker), FastAPI, React 18 + Vite + Tailwind CSS, trec_eval for IR evaluation

**Final grade:** 15.8/20

# Group - 35 (2/4)

* Alexandre Santos ([AlexTrofalealeo](https://github.com/AlexTrofalealeo))
* Filipe Cardoso ([filipecardoso0](https://github.com/filipecardoso0))
* 
* 

## Milestones
### [M1 - Data Pipeline](./Milestone1) _(Grade: 74.6%)_

This milestone aimed at building a maintainable movie dataset from heterogeneous sources.

- **Data Collection:** TMDB API integration (movie details, credits, reviews, keywords) + web scraping of IMDB and Rotten Tomatoes ratings (BeautifulSoup) from a Kaggle seed dataset; handled API rate limiting with retry logic
- **Cleaning:** Handled missing values, duplicates, type inconsistencies, and outliers across movies, cast, genres, reviews, and people entities
- **Transformation:** Normalized relational structure (movies, genres, cast, people, reviews) with foreign keys; created junction tables for many-to-many relationships (ETL pipeline, relational modeling)
- **Aggregation:** Computed genre-level statistics (average revenue, popularity, budget) and cast-movie popularity metrics
- **Exploratory Analysis:** Word clouds for reviews/overviews, genre revenue/popularity/budget distributions, temporal trends, correlation matrices (EDA, data quality assessment)
- **Web Scraping Ethics:** Considered ToS implications for IMDB/Rotten Tomatoes scraping (educational use only)

**Output:** Structured CSV/JSON datasets ready for indexing (movies, cast, genres, reviews, people + aggregated views)

---

### [M2 - Search Engine](./Milestone2) _(Grade: 79.0%)_

This milestone aimed at deploying a Solr-based keyword search engine with custom boosted ranking and evaluating retrieval effectiveness.

- **Schema Design:** Custom `boosted_text` field type (ASCII folding, lowercasing, English minimal stemming) applied to title, overview, cast names, bios, reviews; numeric fields for scores, popularity, dates (Solr schema design, text analysis)
- **Indexing:** Loaded ~5k movie documents with nested structures (genres, reviews, cast) into Solr via Docker (inverted index, Docker orchestration)
- **Boosted Ranking:** Implemented field-level boosting (title^3, overview^2, cast^1.5, reviews^1) and function queries combining popularity, vote average, and recency (TF-IDF/BM25, field boosting, function queries)
- **Evaluation:** 5 test queries with manual relevance judgments (qrels); compared 3 configurations (simple, semantic, boosted) using trec_eval — Precision@10, MAP, nDCG, Precision-Recall curves (relevance judgment, IR evaluation metrics)

**Results:** Boosted configuration outperformed simple and semantic baselines across most queries

---

### [M3 - Semantic Search](./Milestone3) _(Grade: 81.0%)_

This milestone aimed at extending the search engine with dense vector search and delivering a complete end-user web application.

- **Embeddings:** Generated 384-dim vectors using `sentence-transformers/all-MiniLM-L6-v2` over concatenated movie text (title + overview + reviews + cast names + genres) (dense retrieval, sentence embeddings)
- **Vector Schema:** Added `knn_vector` field (HNSW, cosine similarity) to Solr schema alongside existing boosted_text fields (HNSW ANN index, hybrid search)
- **Hybrid Search:** FastAPI backend (`/query` endpoint) converts user query to embedding → Solr KNN search → returns ranked results (REST API design, cosine similarity)
- **Web UI (React 18 + Vite + Tailwind):** Search page with real-time results, filters (genre, year, score range), skeleton loaders, toast notifications, responsive design, Radix UI primitives for accessible components (Select, RadioGroup, Tooltip) (React component architecture, Tailwind CSS)
- **Evaluation:** Reused M2 evaluation pipeline (trec_eval) to compare semantic vs. boosted ranking on the same qrels (IR evaluation of vector search)

**UI Features:** Search bar with debounce, faceted filters, movie cards with poster/ratings/overview, loading skeletons, error toasts, keyboard navigation

## Solr Boosted Setup

1. Start Docker Engine

2. Run Commands

```bash
# Move to directory
cd Milestone2/project

# Run Solr Docker Startup Script
wsl bash moviehub_startup.sh
```

3. Open Solr Admin in http://localhost:8983

### Update Schema

1. Run Command

```bash
# Run Solr Docker Startup Script
wsl bash moviehub_updateSchema.sh
```

## Run Evaluation

```bash
# Move to directory
cd Milestone2/project

# Run Evaluation Script
sh evaluation.sh
```

## Run Semantic Search

1. Move to directory
```bash
cd Milestone3/project
```

2. Convert **movies.json** to **semantic_movies.json** *(file is too large, can't be pushed to Github)*
```bash
python ./scripts/get_embeddings.py data/movies.json
```

3. Run Docker Setup Script
```bash
bash moviehub_startup.sh
```

4. Execute Query
```bash
sh query.sh  
```

## Run M3 Evaluation

```bash
# Move to directory
cd Milestone3/project/scripts

# Run Evaluation Script
python eval.py
```