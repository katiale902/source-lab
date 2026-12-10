# Lab 01: How the web works

**Level:** Absolute beginner | **Time:** 2–3 hours | **Status:** Ready to study

## Objective
Understand how a browser retrieves a webpage and distinguish clients, servers, DNS, HTTP and HTTPS.

## Foundations
The internet is a network of interconnected networks. The web is a service that uses the internet to exchange resources. A browser is a client; a server responds to requests. DNS resolves domain names to records such as IP addresses. HTTP defines requests and responses; HTTPS protects HTTP traffic in transit using TLS. HTML describes page structure, CSS presentation and JavaScript behavior. A backend handles server-side logic and may access a database.

## Visual guide

```mermaid
flowchart TD
 A[Browser enters URL] --> B[Resolve domain if needed]
 B --> C[Connect to server]
 C --> D[HTTP request]
 D --> E[HTTP response]
 E --> F[Browser renders HTML CSS and JavaScript]
```

This is a simplified sequence; HTTPS uses TLS, and caching can skip steps.

| Technology | Everyday analogy | Example |
|---|---|---|
| HTML | House structure | Headline and paragraph |
| CSS | Interior design | Typeface, color and spacing |
| JavaScript | Functional controls | Button changes the theme |

## Mobile supplement: cinematic editorial playground

[View the playground source](playground.html). Download the HTML file and open it in a browser that executes local HTML, or use a trusted HTML editor. GitHub's normal file viewer displays source rather than running it. No hosting has been configured.

The playground lets you change headline content, typeface, font size, alignment, italics and theme, and see the resulting HTML and CSS. Predict, change one setting, observe, and explain. For example, changing Georgia to Helvetica changes the visual character without changing the headline's meaning.

```css
#headline {
  font-family: Georgia, serif;
  font-size: 34px;
}
```

Try replacing Georgia with Helvetica and the fallback serif with sans-serif. Then change only 34px to 44px and observe wrapping. Fonts vary by device.

This is an optional preview of later HTML, CSS and JavaScript lessons, not a requirement to master those languages today. Complete the desktop network investigation when a computer is available.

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
- [ ] Optional: if you forked the repository, commit your sanitized notes to your fork. Git is not required for this lab.

## Knowledge check
1. What is the difference between the internet and the web?
2. What does DNS do?
3. What is the difference between an HTTP request and response?
4. What does HTTPS protect, and what does it not guarantee?
5. What are the roles of HTML, CSS and JavaScript?

## References
- [MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)

## Next

[Lab 02: Reading the evidence](../02-reading-the-evidence/README.md) takes a working page apart with the same developer tools.

[Return to Source Lab](../../README.md)
