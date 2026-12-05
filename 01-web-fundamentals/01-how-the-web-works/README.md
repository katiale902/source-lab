# Lesson 01 — How the Web Works

**Level:** Absolute beginner | **Time:** 2–3 hours | **Status:** Ready to study

## Objective
Understand how a browser retrieves a webpage and distinguish clients, servers, DNS, HTTP and HTTPS.

## Foundations
The internet is a network of interconnected networks. The web is a service that uses the internet to exchange resources. A browser is a client; a server responds to requests. DNS resolves domain names to records such as IP addresses. HTTP defines requests and responses; HTTPS protects HTTP traffic in transit using TLS. HTML describes page structure, CSS presentation and JavaScript behavior. A backend handles server-side logic and may access a database.

## Tools
A desktop browser (Chrome, Edge or Firefox), its built-in developer tools, and GitHub. No installations or coding required.

## Practical lab
1. Open https://example.com in a browser. This is a reserved example domain.
2. Open Developer Tools (F12 or the browser menu), select Network and reload the page.
3. Select the main document request. Record its request method, status code and content type. GET requests a resource; a 200 status means success. Other status codes may occur: record what you actually see.
4. Inspect the Elements/Inspector tab to locate the page heading and paragraph. These are HTML elements.
5. Draw a simplified request flow: browser → DNS resolution (if needed) → server connection → HTTP request → HTTP response → browser rendering. For HTTPS, TLS protects the exchange. Caches and redirects may alter the actual sequence.
6. Complete the [lab notes](lab-notes.md). Do not publish cookies, authorization headers, IP addresses tied to personal systems or raw network captures.

## Deliverable and completion criteria
- [ ] Explain client, server, DNS, HTTP and HTTPS in your own words.
- [ ] Record one observed document request and response status.
- [ ] Identify a heading and paragraph in the inspector.
- [ ] Complete the request-flow explanation and lab notes.
- [ ] Commit sanitized findings to GitHub.

## Knowledge check
1. What is the difference between the internet and the web?
2. What does DNS do?
3. What is the difference between an HTTP request and response?
4. What does HTTPS protect, and what does it not guarantee?
5. What are the roles of HTML, CSS and JavaScript?

## References
- [MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)

[Return to Source Lab](../../README.md)
