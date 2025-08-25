# Python Web Scraper for Links & Emails 🕸️

A command-line tool built in Python to scrape a webpage for all of its links and email addresses. This project is designed as a basic reconnaissance tool for educational purposes in cybersecurity.



## Features

* **Dual Scraping:** Extracts two types of data in a single run:
    * **Links:** Finds all hyperlinks on the page.
    * **Emails:** Finds all email addresses mentioned in the page text.
* **Absolute URL Conversion:** Intelligently converts relative links (e.g., `/about-us`) into full, absolute URLs.
* **Duplicate Removal:** Uses sets to ensure the final lists of links and emails are clean and unique.
* **Built with Industry-Standard Libraries:** Uses `requests` for fetching web pages and `BeautifulSoup4` for parsing HTML.

## Requirements

* Python 3
* `requests` library
* `beautifulsoup4` library

## How to Use

1.  Clone or download the repository.
2.  Navigate to the project directory and install the necessary libraries:
    ```bash
    pip install requests beautifulsoup4
    ```
3.  Run the script:
    ```bash
    python scraper.py
    ```
4.  Follow the prompt to enter the full URL of the website you wish to scrape.

## ⚠️ Disclaimer

This tool is for educational purposes only. Only use this scraper on websites for which you have explicit permission. Unauthorized scraping may violate a website's terms of service.