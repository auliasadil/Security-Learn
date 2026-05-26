# SQL Injection: Technical Summary

This document provides a technical summary of **SQL Injection (SQLi)** based on the educational materials provided by the Web Security Academy.

---

## 1. What is SQL Injection (SQLi)?
SQL injection is a critical web security vulnerability that occurs when user-supplied input is directly concatenated or appended into a database query instead of being handled as parameterized data. This enables a client to interfere with the logical execution of database queries.

### The Impact
* **Confidentiality:** Attackers can read sensitive data (passwords, PII, credit card details).
* **Integrity:** Attackers can modify, corrupt, or delete data.
* **Server Compromise:** In some environments, SQLi can be escalated to achieve Remote Code Execution (RCE) on the database server or access back-end systems.

---

## 2. Common SQL Injection Types & Vulnerability Patterns

### A. Retrieving Hidden Data (WHERE Clause Modification)
* **Context:** Often occurs in queries filtering catalog items (like category pages).
* **Vulnerable Query:**
  ```sql
  SELECT * FROM products WHERE category = 'Gifts' AND released = 1
  ```
* **Injection Vector:** Inserting `' OR 1=1--` to bypass constraints (such as `released = 1`), forcing the database to return all items since `1=1` is always true, and the `--` comments out the rest of the query.

### B. Subverting Application Logic (Authentication Bypass)
* **Context:** Typically targets login forms.
* **Vulnerable Query:**
  ```sql
  SELECT * FROM users WHERE username = 'administrator' AND password = ''
  ```
* **Injection Vector:** Entering `administrator'--` as the username causes the query to evaluate without checking the password column:
  ```sql
  SELECT * FROM users WHERE username = 'administrator'--' AND password = ''
  ```

### C. UNION-Based Attacks (Cross-Table Data Retrieval)
* **Context:** Occurs when the application returns query results directly to the user interface.
* **Mechanism:** An attacker appends the results of their own custom query to the original results using the `UNION` operator.
* **Example Payload:** `' UNION SELECT username, password FROM users--`

### D. Blind SQL Injection (Inferential)
When the application does not return SQL results or error details directly in the response:
* **Boolean-Based:** Injecting true/false conditions and observing if the page layout changes.
* **Time-Based:** Injecting delays (e.g., `pg_sleep(10)`) to infer conditions based on response time.
* **Out-of-Band (OAST):** Triggering an external network lookup (such as DNS query to a server controlled by the attacker) to exfiltrate data.

### E. Second-Order (Stored) SQLi
* **Mechanism:** User input is successfully and safely stored in the database initially. However, the application later retrieves that stored string and unsafely executes it inside another query, triggering SQL injection after the initial request has finished.

---

## 3. Recommended Remediation & Prevention

The most robust way to secure applications against SQL Injection is separating the query structure from the input parameters:

1. **Prepared Statements (Parameterized Queries):** Compile the query framework first and bind inputs purely as data values.
2. **Stored Procedures:** Used with parameterized execution.
3. **Input Sanitization / Allowlisting:** Restrict inputs strictly to expected formats (e.g., forcing numeric IDs to be integers).
