# 🤖 Redrob AI Candidate Discovery Engine

An AI-powered Candidate Discovery and Ranking System built for the **Redrob AI Hackathon**.

This project uses **Semantic Search**, **Sentence Transformers**, **FAISS Vector Search**, and a **Hybrid Ranking Engine** to intelligently retrieve and rank the most relevant candidates for a given job description.

---

# 🚀 Features

- Semantic Candidate Profiling
- Sentence Transformer Embeddings
- FAISS Vector Database
- Hybrid Candidate Ranking
- Explainable AI Recommendations
- Candidate Skill Matching
- Role Compatibility Scoring
- Career Relevance Analysis
- Behavioral Signal Scoring
- Streamlit Interactive Dashboard
- CSV Submission Generator

---

# 🏗 Project Architecture

```
                Job Description
                       │
                       ▼
         Sentence Transformer Embedding
                       │
                       ▼
                FAISS Semantic Search
                       │
              Top-K Candidate Retrieval
                       │
                       ▼
              Hybrid Ranking Engine
         ┌──────────┬──────────┬──────────┐
         │          │          │          │
         ▼          ▼          ▼          ▼
   Semantic     Skill      Career     Behavior
    Score       Match       Score      Score
         │
         ▼
     Final Candidate Score
         │
         ▼
  Explainable Recommendation
         │
         ▼
      Top Ranked Candidates
```

---

# 📂 Project Structure

```
india_runs_ai_recruiter/

│
├── app/
│     streamlit_app.py
│
├── config/
│     job_features.json
│     ranking_config.json
│
├── data/
│     sample_candidates.json
│
├── embeddings/
│     embedder.py
│     build_index.py
│
├── features/
│     candidate_parser.py
│
├── models/
│     candidate_index.faiss
│     candidate_metadata.pkl
│
├── pipeline/
│     shortlist.py
│
├── ranking/
│     scorer.py
│     explain.py
│     role_match.py
│     semantic_skill_match.py
│     rules.py
│
├── submission/
│     create_submission.py
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# ⚙ Technologies Used

### Programming Language

- Python 3.10

### Machine Learning

- Sentence Transformers
- HuggingFace Transformers
- Scikit-learn

### Vector Search

- FAISS

### Dashboard

- Streamlit

### Data Processing

- Pandas
- NumPy

### Visualization

- Plotly

---

# 🧠 AI Pipeline

### Step 1

Parse candidate profile

↓

### Step 2

Generate semantic profile

↓

### Step 3

Generate Sentence Transformer embeddings

↓

### Step 4

Store embeddings inside FAISS

↓

### Step 5

Embed Job Description

↓

### Step 6

Retrieve Top-K semantic candidates

↓

### Step 7

Hybrid Ranking

- Semantic Similarity
- Semantic Skill Match
- Career Match
- Role Compatibility
- Behavior Score
- Experience Score

↓

### Step 8

Generate Explainable Recommendation

↓

### Step 9

Generate Submission CSV

---

# 🧮 Hybrid Ranking Formula

```
Final Score =
0.30 × Semantic Similarity
+
0.20 × Semantic Skill Match
+
0.20 × Career Match
+
0.15 × Role Compatibility
+
0.10 × Behavior Score
+
0.05 × Experience Score
```

---

# 📊 Explainable AI

Instead of returning only a score, every recommendation includes an explanation.

Example:

```
Backend Engineer | SQL, Spark

6.9 yrs

Strong AI Role

Excellent Semantic Match

Relevant Skills

Production AI Experience

Response Rate 0.78

Open to Work
```

---

# ▶ Running the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Build Candidate Index

```bash
python -m embeddings.build_index
```

---

### Test Semantic Search

```bash
python -m embeddings.search
```

---

### Generate Submission

```bash
python -m submission.create_submission
```

---

### Launch Streamlit Dashboard

```bash
streamlit run app/streamlit_app.py
```

---

# 📈 Sample Output

```
Rank    Candidate                     Score

1       AI Research Engineer          0.894

2       Recommendation Engineer       0.887

3       Backend Engineer              0.876

4       ML Engineer                   0.864

...
```

---

# 📦 Output

The project generates

```
submission.csv
```

with the format

```
candidate_id

rank

score

reasoning
```

---

# 💡 Key Highlights

✔ Semantic Candidate Search

✔ Explainable AI

✔ Hybrid Ranking Model

✔ FAISS Vector Retrieval

✔ Sentence Transformer Embeddings

✔ Role Compatibility Engine

✔ Streamlit Dashboard

✔ Submission CSV Generator

---

# 👩‍💻 Author

**Preethi R**

Artificial Intelligence & Data Science

Redrob AI Hackathon Submission

---

# 📄 License

This project was developed for educational and hackathon purposes.
