# Web Request Analysis: Interactive Endpoints & Input Vectors

An analysis of all crawled pages for the **"SQL injection vulnerability in WHERE clause allowing retrieval of hidden data"** lab reveals that there are **no state-changing `POST` or `PUT` endpoints (such as forms or API submission endpoints)** exposed in the HTML structure of the application. 

Instead, all interactivity and data fetching are handled entirely via query parameters in `GET` requests.

---

## Identified Interactive Input Vectors

The main interactive endpoint is the product catalog category filter, which accepts user input through URL parameters to execute a `WHERE` clause database query:

### 1. Catalog Category Filter
* **Request Method:** `GET`
* **Target Endpoint (Path):** `/filter`
* **Query Parameter:** `category`
* **HTML Element (Input Vector):**
  ```html
  <a class="filter-category" href="/filter?category=Accessories">Accessories</a>
  <a class="filter-category" href="/filter?category=Corporate+gifts">Corporate gifts</a>
  <a class="filter-category" href="/filter?category=Gifts">Gifts</a>
  <a class="filter-category" href="/filter?category=Lifestyle">Lifestyle</a>
  ```

---

## How It Works Conceptually

When a user clicks on a category link (e.g., `/filter?category=Gifts`), the application sends a `GET` request to the server. The application server uses the value of the `category` parameter to construct a dynamic database query:

```sql
-- Conceptual backend query structure:
SELECT * FROM products WHERE category = 'Gifts' AND released = 1
```

Because this query is dynamic, the `category` query parameter acts as the primary input vector through which database query logic is evaluated.

---

## Programmatic Access Example (Python)

To query this endpoint programmatically using Python's `requests` library:

```python
import requests

url = "https://0a8600d504e3f11a80df7bff00c400fe.web-security-academy.net/filter"
params = {
    "category": "Gifts"
}

try:
    response = requests.get(url, params=params, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Number of characters in response: {len(response.text)}")
except Exception as e:
    print(f"Error occurred: {e}")
```
