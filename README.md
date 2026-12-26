# Resume Screening and Job Recommendation

## Run
    pip install -r requirements.txt
    python make_samples.py
    python test_matcher.py
    streamlit run app.py

## How it works
1. **Text extraction:** pdfplumber reads the PDF. Scanned (image) PDFs are not supported.
2. **NLP preprocessing:** lowercase, tokenise, remove stop words, trim plurals.
3. **Information extraction:** skills from a fixed list, degrees and years of experience by pattern matching.
4. **Matching:** TF-IDF (words and word pairs) with cosine similarity between resume and job.
5. **Score (0-100):** 60% required skills covered, 30% text similarity, 10% experience. These weights are a design choice.

## Data and testing
The resumes and jobs in this project are small made-up samples. Results are in `test_results.csv`.

## Limitations
Only listed skills are detected, and experience is read only from phrases like "2 years of experience".
## Test results
| Resume | Top job | Score |
|---|---|---|
| ml_fresher | Machine Learning Intern | 79.9 |
| java_dev | Java Developer | 83.0 |
| web_fresher | Web Developer | 81.1 |
| java_dev with a custom Java job description | Your job description | 80.6 |