import os
import time
import urllib.parse
import requests
from bs4 import BeautifulSoup

class SimpleCrawler:
    def __init__(self, base_url, delay=1):
        self.base_url = base_url
        self.parsed_base = urllib.parse.urlparse(base_url)
        self.visited = set()
        self.delay = delay

    def is_same_domain(self, url):
        parsed_url = urllib.parse.urlparse(url)
        return parsed_url.netloc == self.parsed_base.netloc or not parsed_url.netloc

    def clean_url(self, url):
        full_url = urllib.parse.urljoin(self.base_url, url)
        parsed = urllib.parse.urlparse(full_url)
        return urllib.parse.urlunparse((parsed.scheme, parsed.netloc, parsed.path, parsed.params, parsed.query, ''))

    def crawl(self, start_url, max_pages=15):
        queue = [self.clean_url(start_url)]
        pages_crawled = 0
        output_dir = "crawled_pages"
        os.makedirs(output_dir, exist_ok=True)

        while queue and pages_crawled < max_pages:
            url = queue.pop(0)
            if url in self.visited:
                continue

            print(f"Crawling: {url}")
            try:
                response = requests.get(url, timeout=10)
                self.visited.add(url)
                pages_crawled += 1

                parsed_url = urllib.parse.urlparse(url)
                safe_path = parsed_url.path.strip("/").replace("/", "_")
                if parsed_url.query:
                    safe_path += "_" + parsed_url.query.replace("=", "_").replace("&", "_")
                if not safe_path:
                    safe_path = "index"
                
                filename = os.path.join(output_dir, f"{safe_path}.html")
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(response.text)
                print(f"-> Saved to {filename}")

                soup = BeautifulSoup(response.text, "html.parser")
                for tag in soup.find_all("a", href=True):
                    href = tag["href"]
                    full_href = self.clean_url(href)
                    if self.is_same_domain(full_href) and full_href not in self.visited:
                        queue.append(full_href)

                time.sleep(self.delay)

            except Exception as e:
                print(f"Failed to crawl {url}: {e}")

if __name__ == "__main__":
    BASE_URL = "https://0a81005b04d0a3cc801e71a20056006d.web-security-academy.net/"
    crawler = SimpleCrawler(BASE_URL, delay=0.5)
    crawler.crawl(BASE_URL, max_pages=15)
