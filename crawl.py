import requests
from datetime import datetime
import os

def crawl_website(url, output_dir="raw_data"):
    os.makedirs(output_dir, exist_ok=True)
    try:
        response = requests.get(url, timeout=10)
        html_content = response.text
        status = response.status_code
    except Exception as e:
        html_content = ""
        status = None
        print(f"Failed to fetch {url}: {e}")

    timestamp = datetime.utcnow().isoformat()
    filename = f"{output_dir}/{url.replace('https://','').replace('/','_')}.html"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    metadata = {
        "url": url,
        "status": status,
        "crawl_timestamp": timestamp,
        "file_path": filename
    }
    
    return metadata

# Example websites
websites = ["https://example.com", "https://httpbin.org"]

for site in websites:
    metadata = crawl_website(site)
    print(metadata)
