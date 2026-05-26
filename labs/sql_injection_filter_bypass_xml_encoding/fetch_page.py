import requests

def main():
    url = "https://0a81005b04d0a3cc801e71a20056006d.web-security-academy.net/"
    print(f"Fetching home page from: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        print(f"Status Code: {response.status_code}")
        
        output_file = "index.html"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(response.text)
        print(f"Successfully saved home page to {output_file}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
