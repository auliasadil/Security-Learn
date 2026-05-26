# XML Encoding Filter Bypass: Technical Explanation

This document explains the concept of **XML Encoding Filter Bypass**, detailing how Web Application Firewall (WAF) signatures can be bypassed using XML entity encoding and how the backend parses this data.

---

## 1. The Architecture of Input Validation

In typical application deployments, requests are screened by an intermediate security component (such as a WAF or an input validation filter) before they reach the core application logic:

```
[ User Request ] 
       │
       ▼
┌──────────────────────────────┐
│ WAF / Input Validation Filter│ ◄── Scans raw text for malicious patterns
└──────────────┬───────────────┘
               │ (If Approved)
               ▼
┌──────────────────────────────┐
│ XML Parser Engine            │ ◄── Decodes XML entities to plain text
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│ SQL Database Engine          │ ◄── Executes resulting query
└──────────────────────────────┘
```

---

## 2. The Bypass Mechanism (Concept)

Security filters often scan for **exact string signatures** (e.g., `' OR 1=1`, `UNION`, `SELECT`, `FROM`). If these strings are found in the raw payload, the request is blocked.

However, XML parsers natively support **XML character entities** (hexadecimal or decimal representation of unicode characters). Because the security filter scans the **raw pre-parsed request** while the database processes the **parsed and decoded request**, a logical mismatch occurs.

### Comparison of Processing Phases

| Phase | Standard Payload | XML-Encoded Payload |
| :--- | :--- | :--- |
| **Raw Request Sent** | `1 UNION SELECT` | `1 &#x55;&#x4e;&#x49;&#x4f;&#x4e; &#x53;&#x45;&#x4c;&#x45;&#x43;&#x54;` |
| **WAF Scans Content** | Signature matches `UNION`. Request **blocked**. | Signature does not match `UNION`. Request **approved**. |
| **XML Parser Processes** | Evaluates string as `1 UNION SELECT`. | Decodes hexadecimal entities to standard characters (`&#x55;` -> `U`, `&#x4e;` -> `N`, etc.), outputting: `1 UNION SELECT`. |
| **SQL Engine Executes** | N/A (Blocked) | Receives parsed payload and executes `UNION SELECT` commands. |

---

## 3. Reference Table: XML Character Entities

| Raw Character | Decimal Representation | Hexadecimal Representation |
| :---: | :--- | :--- |
| `'` | `&#39;` | `&#x27;` |
| ` ` (Space) | `&#32;` | `&#x20;` |
| `U` | `&#85;` | `&#x55;` |
| `S` | `&#83;` | `&#x53;` |
| `-` | `&#45;` | `&#x2d;` |

---

## 4. Remediation & Defense

To secure applications against encoding-based bypass attacks:

1. **Perform Validation After Decoding (Canonicalization):** Ensure any decoding (URL decoding, XML entity decoding, HTML entity decoding) is fully completed *before* the data is analyzed by the security filter.
2. **Parameterized Queries:** Use prepared statements at the database level. Since the parameter values are never executed as database commands (even after XML decoding), SQL injection remains impossible regardless of how the input is encoded.
