# Web Request Analysis: Interactive Endpoints & Input Vectors

An analysis of the crawled files for the **"SQL injection with filter bypass via XML encoding"** lab reveals two primary interactive endpoints accepting `POST` requests.

---

## Identified Interactive Endpoints

### 1. User Authentication (Login)
* **File Location:** `crawled_pages/my-account.html` (Line 52)
* **HTTP Method:** `POST`
* **Target Endpoint (Action):** `/login`
* **Inputs:**
  * `csrf` (hidden token)
  * `username` (text input)
  * `password` (text input)

### 2. Product Stock Checker (XML Request Payload)
* **File Location:** Present on all product details pages (e.g., `product_productId_1.html`, line 58)
* **HTTP Method:** `POST`
* **Target Endpoint (Action):** `/product/stock`
* **Associated Client Scripts:** 
  * `/resources/js/xmlStockCheckPayload.js`
  * `/resources/js/stockCheck.js`

---

## Stock Check Form Mechanism (XML Data Submission)

While the HTML element displays standard input elements:
```html
<form id="stockCheckForm" action="/product/stock" method="POST">
    <input required type="hidden" name="productId" value="1">
    <select name="storeId">
        <option value="1">London</option>
        <option value="2">Paris</option>
        <option value="3">Milan</option>
    </select>
    <button type="submit" class="button">Check stock</button>
</form>
```

The underlying javascript `xmlStockCheckPayload.js` overrides default form submission, converting parameters into an XML document before sending it to the server with `Content-Type: application/xml`.

### XML Request Schema:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<stockCheck>
    <productId>1</productId>
    <storeId>2</storeId>
</stockCheck>
```

---

## Programmatic Access Example (Python)

To query the `/product/stock` endpoint programmatically with Python's `requests` library utilizing the correct XML `Content-Type`:

```python
import requests

url = "https://0a81005b04d0a3cc801e71a20056006d.web-security-academy.net/product/stock"

# Define the XML payload payload
xml_payload = """<?xml version="1.0" encoding="UTF-8"?>
<stockCheck>
    <productId>1</productId>
    <storeId>2</storeId>
</stockCheck>
"""

headers = {
    "Content-Type": "application/xml"
}

try:
    response = requests.post(url, data=xml_payload, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    print("Response text:")
    print(response.text)
except Exception as e:
    print(f"Error occurred: {e}")
```
