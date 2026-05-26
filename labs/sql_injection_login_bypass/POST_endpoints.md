# Web Request Analysis: POST & PUT Endpoints

Based on the crawled pages, the primary interactive endpoint that accepts state-changing actions (such as `POST`) is the login form found in `my-account.html`.

## Identified Interactive Endpoint

### 1. User Authentication (Login)
* **File Location:** `crawled_pages/my-account.html` (Lines 52–59)
* **HTTP Method:** `POST`
* **Target Endpoint (Action):** `/login`
* **Form Structure:**
  ```html
  <form class="login-form" method="POST" action="/login">
      <input required type="hidden" name="csrf" value="Ul5ZRanNyBaRcNDLW7NITj3eWBzkztYQ">
      <label>Username</label>
      <input required type="username" name="username" autofocus>
      <label>Password</label>
      <input required type="password" name="password">
      <button class="button" type="submit"> Log in </button>
  </form>
  ```

---

## Form Parameters Breakdown

| Field Name | Type | Purpose / Description |
| :--- | :--- | :--- |
| `csrf` | `hidden` | Anti-CSRF token to prevent Cross-Site Request Forgery attacks. |
| `username` | `username` | The username credential entered by the user. |
| `password` | `password` | The password credential entered by the user. |

---

## Programmatic Access Example (Python)

To programmatically interact with this `POST` endpoint using Python's `requests` library, you can simulate a form submission like this:

```python
import requests

url = "https://0acd00f804e5a8c3819c3f3e007e00d4.web-security-academy.net/login"

# Data parameters matching the form inputs
payload = {
    "csrf": "Ul5ZRanNyBaRcNDLW7NITj3eWBzkztYQ",  # Note: CSRF token values expire/change per session
    "username": "your_username",
    "password": "your_password"
}

try:
    response = requests.post(url, data=payload, timeout=10)
    print(f"Status Code: {response.status_code}")
    print("Response headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}")
except Exception as e:
    print(f"Error occurred: {e}")
```
