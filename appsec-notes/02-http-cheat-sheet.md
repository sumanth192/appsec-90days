# HTTP Cheat Sheet for AppSec & Pentesters

A practical HTTP reference for web application security testing, API pentesting, Burp Suite, and bug bounty hunting.

> Use these techniques only on systems you own or are explicitly authorized to assess.

## 1. HTTP Request and Response Structure

An HTTP request consists of:

1. Request line
2. Headers
3. Blank line
4. Optional body

### Example HTTP/1.1 request

```http
POST /api/login HTTP/1.1
Host: example.com
User-Agent: Mozilla/5.0
Accept: application/json
Content-Type: application/json
Authorization: Bearer eyJhbGciOi...
Cookie: session=abc123
Content-Length: 45

{"username":"admin","password":"password"}
```

### Example HTTP response

```http
HTTP/1.1 200 OK
Date: Wed, 16 Dec 2026 05:00:00 GMT
Content-Type: application/json
Set-Cookie: session=xyz789; HttpOnly; Secure; SameSite=Lax
Cache-Control: no-store
Content-Length: 27

{"message":"Login success"}
```

## 2. HTTP Methods

| Method | Purpose | Security testing angle |
|---|---|---|
| `GET` | Retrieve data | IDOR, information disclosure |
| `POST` | Submit data | Injection, CSRF, mass assignment |
| `PUT` | Replace a resource | Unauthorized modification |
| `PATCH` | Partially update a resource | Mass assignment, privilege escalation |
| `DELETE` | Delete a resource | Unauthorized deletion |
| `HEAD` | Retrieve headers only | Information disclosure |
| `OPTIONS` | Discover supported communication options | Method enumeration, CORS behavior |
| `TRACE` | Diagnostic method | Cross-Site Tracing (XST) risk; generally disable unless needed |
| `CONNECT` | Establish a tunnel | Proxy configuration issues |

### HTTP method properties

| Property | Meaning | Methods |
|---|---|---|
| Safe | Intended not to change server state | `GET`, `HEAD`, `OPTIONS`, `TRACE` |
| Idempotent | Repeating the same request has the same intended effect | `GET`, `HEAD`, `PUT`, `DELETE`, `OPTIONS`, `TRACE` |
| Cacheable | May be stored by caches under applicable rules | Primarily `GET` and `HEAD`; some `POST` responses can be cacheable |

## 3. HTTP Status Codes

| Code | Meaning | Pentesting relevance |
|---|---|---|
| `200` | OK | Successful request |
| `201` | Created | Resource creation |
| `202` | Accepted | Asynchronous processing |
| `204` | No Content | Successful operation without a response body |
| `301` | Moved Permanently | Redirect behavior |
| `302` | Found | Redirect behavior |
| `304` | Not Modified | Cache behavior |
| `400` | Bad Request | Input validation and parser behavior |
| `401` | Unauthorized | Authentication required or failed |
| `403` | Forbidden | Authorization enforcement |
| `404` | Not Found | Resource discovery; do not assume this proves access control |
| `405` | Method Not Allowed | HTTP method restrictions |
| `408` | Request Timeout | Request handling |
| `409` | Conflict | State management and race conditions |
| `413` | Content Too Large | Request-size handling |
| `415` | Unsupported Media Type | Content-type validation |
| `422` | Unprocessable Content | Input validation |
| `429` | Too Many Requests | Rate limiting |
| `500` | Internal Server Error | Error disclosure and exception handling |
| `502` | Bad Gateway | Proxy/backend behavior |
| `503` | Service Unavailable | Availability and overload handling |
| `504` | Gateway Timeout | Backend timeout behavior |

**Pentester tip:** A status code alone does not prove a vulnerability. Compare response bodies, headers, timing, and behavior across authorized test cases.

## 4. Important HTTP Request Headers

| Header | Purpose | What to inspect |
|---|---|---|
| `Host` | Identifies the target host | Host header injection and host validation |
| `User-Agent` | Identifies the client | Input handling and logging |
| `Referer` | Indicates the referring page | Unsafe trust assumptions; it is not a security boundary |
| `Origin` | Identifies the request origin | CORS validation and CSRF-related behavior |
| `Cookie` | Sends browser cookies | Session handling and cookie scope |
| `Authorization` | Sends authentication credentials | Token validation and authorization |
| `Content-Type` | Describes the request body format | Parser differences and validation |
| `Content-Length` | Declares the message body length | Request parsing and intermediary consistency |
| `Transfer-Encoding` | Describes transfer coding | HTTP request smuggling and parser disagreement |
| `Accept` | Lists acceptable response formats | Content negotiation |
| `X-Forwarded-For` | Commonly carries client IP information through proxies | Trust assumptions and rate-limit implementation |
| `X-Forwarded-Host` | Commonly carries original host information | Host trust and URL generation |
| `X-Forwarded-Proto` | Commonly carries original protocol information | HTTPS/proxy behavior |

> `X-Forwarded-*` headers are not inherently trustworthy. Applications should only trust them from explicitly configured reverse proxies.

## 5. Important HTTP Response Headers

| Header | Security purpose |
|---|---|
| `Strict-Transport-Security` | Instructs browsers to use HTTPS for the host |
| `Content-Security-Policy` | Restricts which sources may load or execute content |
| `X-Content-Type-Options: nosniff` | Prevents MIME-type sniffing in supported browser contexts |
| `X-Frame-Options` | Controls whether a page can be framed; CSP `frame-ancestors` is the modern flexible control |
| `Referrer-Policy` | Controls referrer information sent with requests |
| `Permissions-Policy` | Restricts access to browser features |
| `Cache-Control` | Controls HTTP caching behavior |
| `Set-Cookie` | Sets browser cookies and their attributes |
| `Access-Control-Allow-Origin` | Defines permitted CORS origins |
| `Access-Control-Allow-Credentials` | Indicates whether credentialed CORS requests are permitted |
| `Cross-Origin-Opener-Policy` | Controls cross-origin window relationships |
| `Cross-Origin-Resource-Policy` | Controls which origins can load a resource |

### Example security headers

```http
Strict-Transport-Security: max-age=31536000; includeSubDomains
Content-Security-Policy: default-src 'self'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=()
```

These are examples, not universal policies. Validate them against application functionality, deployment architecture, and browser requirements. Only enable `includeSubDomains` or preload-related settings when all relevant subdomains are HTTPS-ready.

## 6. Cookies and Session Security

### Example cookie

```http
Set-Cookie: sessionid=abc123; Secure; HttpOnly; SameSite=Lax; Path=/
```

| Attribute | Purpose | Testing focus |
|---|---|---|
| `Secure` | Sends the cookie over HTTPS only | Missing `Secure` on sensitive cookies |
| `HttpOnly` | Prevents JavaScript access through `document.cookie` | Missing `HttpOnly` where JavaScript access is unnecessary |
| `SameSite` | Controls when cookies are sent in cross-site contexts | CSRF exposure and application compatibility |
| `Domain` | Controls eligible hosts | Overly broad cookie scope |
| `Path` | Controls eligible URL paths | Cookie scope; not a strong security boundary |
| `Expires` | Sets an absolute expiry time | Excessively long-lived cookies |
| `Max-Age` | Sets cookie lifetime in seconds | Session expiration behavior |

### Session testing checklist

- [ ] Does the session ID change after login?
- [ ] Is the session invalidated after logout?
- [ ] Does password reset invalidate relevant existing sessions?
- [ ] Are sessions rotated after privilege changes?
- [ ] Can a disabled account continue using an existing session?
- [ ] Are session tokens unpredictable and securely generated?
- [ ] Does the application reject expired or revoked tokens?
- [ ] Are cookies scoped to the minimum required domain and path?

## 7. Authentication and Authorization

### Common authentication mechanisms

**Basic authentication**

```http
Authorization: Basic dXNlcjpwYXNzd29yZA==
```

The value is Base64-encoded, not encrypted. Use only over HTTPS.

**Bearer token**

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Session cookie**

```http
Cookie: sessionid=abc123
```

| Mechanism | Common testing areas |
|---|---|
| Basic Auth | Weak credentials, HTTPS enforcement, credential exposure |
| Bearer Token | Token validation, expiration, scopes, revocation |
| JWT | Signature verification, claims validation, algorithm handling, key management |
| Session Cookie | Session fixation, hijacking, invalidation, cookie attributes |
| API Key | Exposure, permissions, rotation, environment separation |

### Authorization testing matrix

| Scenario | Expected result |
|---|---|
| User A accesses their own resource | Allow, subject to policy |
| User A accesses User B's resource | Deny unless explicitly authorized |
| Unauthenticated user accesses a protected API | Deny |
| Normal user accesses an admin-only endpoint | Deny |
| User changes a role, owner ID, or account ID in a request | Reject unauthorized changes |

Look for IDOR/BOLA, broken function-level authorization, privilege escalation, and mass assignment. Test with separate accounts and resources you are authorized to use.

## 8. CORS Quick Reference

### Example preflight request

```http
OPTIONS /api/profile HTTP/1.1
Host: example.com
Origin: https://attacker.example
Access-Control-Request-Method: PUT
Access-Control-Request-Headers: authorization,content-type
```

### Example response to inspect

```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://attacker.example
Access-Control-Allow-Methods: GET, POST, PUT
Access-Control-Allow-Headers: Authorization, Content-Type
Access-Control-Allow-Credentials: true
```

This response is only a test example; whether it is vulnerable depends on the application's origin trust model and the sensitivity of the exposed data.

### CORS testing checklist

- [ ] Is an arbitrary origin reflected?
- [ ] Is the `null` origin accepted unexpectedly?
- [ ] Is `Access-Control-Allow-Credentials: true` combined with an unsafe origin policy?
- [ ] Are sensitive API responses readable by untrusted origins?
- [ ] Are subdomains trusted too broadly?
- [ ] Are preflight requests handled correctly?
- [ ] Does the server validate origins using exact allowlists rather than unsafe substring or suffix matching?

**Remember:** CORS is a browser-enforced cross-origin policy, not an authentication or authorization mechanism.

## 9. HTTP Caching

| Header/directive | Purpose |
|---|---|
| `Cache-Control: no-store` | Directs caches not to store the response |
| `Cache-Control: no-cache` | Requires revalidation before reuse |
| `Cache-Control: private` | Restricts storage to a private cache |
| `Cache-Control: public` | Allows storage by shared caches when other rules permit |
| `Expires` | Provides an expiration date/time |
| `ETag` | Provides a resource validator/version identifier |
| `Vary` | Specifies request headers that affect response selection |

### Security testing areas

- Sensitive pages cached by shared proxies.
- User-specific responses served to another user.
- Cache poisoning through untrusted inputs or incorrectly keyed headers.
- Cache deception caused by URL and file-extension handling.
- Incorrect cache variation for authenticated content.

For sensitive responses, a policy such as the following is often appropriate:

```http
Cache-Control: no-store
```

Review the complete cache configuration, including CDN and reverse-proxy behavior.

## 10. Common Content Types

| Content-Type | Typical usage |
|---|---|
| `application/json` | JSON APIs |
| `application/xml` | XML documents and APIs |
| `application/x-www-form-urlencoded` | HTML form submissions |
| `multipart/form-data` | Form submissions with file uploads |
| `text/html` | HTML pages |
| `text/plain` | Plain text |
| `application/octet-stream` | Arbitrary binary data |

**Pentesting focus:** Verify that the server validates the declared content type, parses the actual body safely, and handles unexpected or conflicting formats consistently.

## 11. Common HTTP-Related Vulnerabilities

| Vulnerability | What to investigate |
|---|---|
| Host Header Injection | Untrusted `Host` and forwarded-host values used in links, redirects, or password-reset URLs |
| HTTP Request Smuggling | Frontend/backend request-parsing disagreement |
| HTTP Response Splitting | Unsafe CRLF handling in response headers |
| CRLF Injection | User-controlled values placed into HTTP headers or logs |
| Open Redirect | Untrusted redirect destinations |
| Web Cache Poisoning | Unkeyed or improperly keyed inputs influencing cached responses |
| Web Cache Deception | Incorrect cache rules for sensitive content |
| CORS Misconfiguration | Overly permissive origin policies |
| Cookie Misconfiguration | Missing or weak security attributes and scope |
| Information Disclosure | Verbose errors, debug headers, and unintended metadata |
| HTTP Method Misconfiguration | Unexpected or unsafe methods accepted |
| IDOR/BOLA | Manipulated resource identifiers without proper object-level authorization |
| Authentication Bypass | Incorrect identity verification or session handling |

## 12. Useful cURL Commands

Replace `example.com` with an authorized test target.

### Basic GET

```bash
curl -i https://example.com/
```

### Show response headers only

```bash
curl -I https://example.com/
```

### Verbose request and response details

```bash
curl -v https://example.com/
```

### POST JSON

```bash
curl -i -X POST https://example.com/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test"}'
```

### Add an authorization token

```bash
curl -i https://example.com/api/profile \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Send a custom cookie

```bash
curl -i https://example.com/dashboard \
  -H "Cookie: sessionid=YOUR_SESSION"
```

### Inspect response headers without the body

```bash
curl -s -D - -o /dev/null https://example.com/
```

### Follow redirects

```bash
curl -i -L https://example.com/
```

### Test OPTIONS

```bash
curl -i -X OPTIONS https://example.com/
```

### Test a custom Host header while connecting to a specific IP

```bash
curl -i https://TARGET_IP/ \
  -H "Host: example.com" \
  --insecure
```

`--insecure` disables certificate verification and should be used only when necessary in a controlled test. Prefer `--resolve example.com:443:TARGET_IP` when you need to connect to a specific IP while preserving the hostname and TLS SNI:

```bash
curl -i --resolve example.com:443:TARGET_IP https://example.com/
```

## 13. Burp Suite HTTP Testing Workflow

1. **Capture traffic:** Browse the application through Burp Proxy. Identify endpoints, parameters, cookies, and API calls.
2. **Map the attack surface:** Review HTTP methods, routes, content types, headers, authentication, and user roles.
3. **Send requests to Repeater:** Change one variable at a time. Compare responses between users and permission levels.
4. **Test input handling:** Inspect parameters, JSON fields, path variables, headers, file uploads, and unusual content types.
5. **Test access controls:** Compare unauthenticated, normal-user, and administrator requests. Check both horizontal and vertical access.
6. **Validate findings:** Confirm impact, eliminate false positives, and document reproducible evidence.

## 14. Quick AppSec/Pentester Checklist

- [ ] Identify HTTP methods and accessible endpoints.
- [ ] Review request and response headers.
- [ ] Check HTTPS and HSTS configuration.
- [ ] Review cookie attributes and session lifecycle.
- [ ] Test authentication and logout behavior.
- [ ] Test horizontal and vertical authorization.
- [ ] Inspect CORS policies.
- [ ] Inspect cache behavior for sensitive responses.
- [ ] Review redirects and Host header handling.
- [ ] Test content-type handling and input validation.
- [ ] Check file-upload handling.
- [ ] Inspect error messages and information disclosure.
- [ ] Review rate limiting and API access controls.
- [ ] Assess HTTP/1.1 and HTTP/2 behavior where in scope.
- [ ] Record evidence and verify business impact.

## 15. Essential References

| Resource | Why it is useful |
|---|---|
| [MDN – HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) | HTTP fundamentals, methods, headers, and status codes |
| [RFC 9110 – HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) | HTTP semantics and core behavior |
| [RFC 9112 – HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112) | HTTP/1.1 message syntax and parsing |
| [RFC 9113 – HTTP/2](https://www.rfc-editor.org/rfc/rfc9113) | HTTP/2 protocol details |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Practical web vulnerability labs |
| [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) | Structured security testing methodology |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Secure implementation guidance |
