import requests

def main():
    url = "https://0acd00f804e5a8c3819c3f3e007e00d4.web-security-academy.net/"
    print(f"Fetching content from: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status Code: {response.status_code}")
        
        output_file = "index.html"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(response.text)
        print(f"Successfully saved content to {output_file}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
