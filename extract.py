from bs4 import BeautifulSoup

def extract_sections(html_content):
    soup = BeautifulSoup(html_content, "html.parser")
    
    data = {
        "navbar": " ".join([item.get_text(strip=True) for item in soup.find_all("nav")]),
        "footer": " ".join([item.get_text(strip=True) for item in soup.find_all("footer")]),
        "homepage": soup.body.get_text(strip=True) if soup.body else "",
        "case_study": ""
    }
    
    case_links = [a['href'] for a in soup.find_all('a', href=True) if "case-study" in a['href']]
    data["case_study"] = ", ".join(case_links)
    
    return data

# Test karo ek file se
with open("raw_data/example.com.html", "r", encoding="utf-8") as f:
    html = f.read()

sections = extract_sections(html)
print(sections)
