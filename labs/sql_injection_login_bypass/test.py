import requests
from bs4 import BeautifulSoup

def main():
    session = requests.Session()
    login_page_url = "https://0acd00f804e5a8c3819c3f3e007e00d4.web-security-academy.net/login"
    
    try:
        response = session.get(login_page_url)
        soup = BeautifulSoup(response.text, "html.parser")
        csrf_token = soup.find("input", attrs={"name": "csrf"})["value"]
        
        payload = {
            "csrf": csrf_token,
            # "username": "' OR 1=1 --",
            "username": "JOJO",
            "password": "123"
        }
        
        post_response = session.post(login_page_url, data=payload, timeout=10)
        
        if "Invalid username or password." in post_response.text:
            print("Login failed: Invalid username or password.")
        else:
            print("Login response received.")
            print(f"Status Code: {post_response.status_code}")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
