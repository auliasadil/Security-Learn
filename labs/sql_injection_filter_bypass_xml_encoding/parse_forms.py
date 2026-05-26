import os
from bs4 import BeautifulSoup

def parse_forms_in_directory(directory_path):
    print(f"Scanning for POST/PUT forms in: {directory_path}\n")
    
    if not os.path.exists(directory_path):
        print(f"Directory {directory_path} does not exist.")
        return
    
    html_files = [f for f in os.listdir(directory_path) if f.endswith(".html")]
    found_forms = {}

    for file_name in html_files:
        file_path = os.path.join(directory_path, file_name)
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            soup = BeautifulSoup(content, "html.parser")
            forms = soup.find_all("form")
            
            for form in forms:
                action = form.get("action", "")
                method = form.get("method", "GET").upper()
                form_id = form.get("id", "[No ID]")
                form_class = form.get("class", "[No Class]")
                
                # Group unique endpoints
                key = (action, method)
                if key not in found_forms:
                    inputs = []
                    for inp in form.find_all(["input", "select", "textarea"]):
                        name = inp.get("name", "[No Name]")
                        inp_type = inp.get("type", inp.name)
                        inputs.append({"name": name, "type": inp_type})
                    
                    found_forms[key] = {
                        "id": form_id,
                        "class": form_class,
                        "inputs": inputs,
                        "sources": [file_name]
                    }
                else:
                    if file_name not in found_forms[key]["sources"]:
                        found_forms[key]["sources"].append(file_name)
                        
        except Exception as e:
            print(f"Error parsing {file_name}: {e}")

    # Output Summary
    print(f"Found {len(found_forms)} unique POST/PUT endpoints:")
    for (action, method), info in found_forms.items():
        print(f"\n--- Endpoint: {action} ({method}) ---")
        print(f"  Form ID: {info['id']}")
        print(f"  Form Class: {info['class']}")
        print(f"  Inputs:")
        for inp in info["inputs"]:
            print(f"    - {inp['name']} ({inp['type']})")
        print(f"  Found in files: {', '.join(info['sources'])}")

if __name__ == "__main__":
    crawled_dir = "crawled_pages"
    parse_forms_in_directory(crawled_dir)
