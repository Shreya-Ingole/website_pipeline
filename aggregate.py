import json
import pandas as pd
import numpy as np

def compute_metrics(all_records):
    df = pd.DataFrame(all_records)
    metrics = {
        "websites_with_case_study": int(df[df['section'] == 'case_study']['isActive'].sum()),
        "active_websites": int(df['isActive'].sum()),
        "inactive_websites": int(len(df) - df['isActive'].sum()),
        "avg_content_length_by_section": df.groupby('section')['content'].apply(lambda x: float(x.str.len().mean())).to_dict()
    }
    return metrics

# Load JSONs
all_records = []
import glob
for file in glob.glob("processed_data/*.json"):
    with open(file, "r", encoding="utf-8") as f:
        all_records.extend(json.load(f))

metrics = compute_metrics(all_records)
print(metrics)

# Save metrics
with open("metrics/summary.json", "w") as f:
    json.dump(metrics, f, indent=2)
