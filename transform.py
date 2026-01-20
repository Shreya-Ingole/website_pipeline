import json
from datetime import datetime

def transform_to_records(website, sections, timestamp):
    records = []
    for section, content in sections.items():
        record = {
            "website": website,
            "section": section,
            "content": content,
            "crawl_timestamp": timestamp,
            "isActive": bool(content.strip())
        }
        records.append(record)
    return records

# Example test
from extract import extract_sections

with open("raw_data/example.com.html", "r", encoding="utf-8") as f:
    html = f.read()

sections = extract_sections(html)
records = transform_to_records("https://example.com", sections, datetime.utcnow().isoformat())

# Save JSON
with open("processed_data/example.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)

print("Records saved to processed_data/example.json")
