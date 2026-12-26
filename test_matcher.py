import pandas as pd
from matcher import extract_text, recommend

jobs = pd.read_csv("jobs.csv")
expected = {"ml_fresher": "Machine Learning Intern", "java_dev": "Java Developer",
            "web_fresher": "Web Developer"}
rows = []
for name, job in expected.items():
    top = recommend(extract_text(f"samples/{name}.pdf"), jobs).iloc[0]
    rows.append({"Resume": name, "Expected": job, "Got": top.Job,
                 "Score": top.Score, "Pass": top.Job == job})
result = pd.DataFrame(rows)
result.to_csv("test_results.csv", index=False)
print(result.to_string(index=False))
