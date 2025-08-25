import requests
from bs4 import BeautifulSoup
import sys
from urllib.parse import urljoin
import re # Import the regular expressions module

def scrape_links(soup, base_url):
    """Parses a BeautifulSoup object and extracts all absolute links."""
    absolute_links = set()
    for a_tag in soup.find_all('a', href=True):
        full_url = urljoin(base_url, a_tag['href'])
        absolute_links.add(full_url)
    return list(absolute_links)

def scrape_emails(soup):
    """Parses a BeautifulSoup object and extracts all email addresses."""
    # This regex pattern finds strings that look like email addresses.
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    # Get all the text from the webpage
    page_text = soup.get_text()
    
    # Find all matches for the email pattern in the text
    emails = re.findall(email_pattern, page_text)
    
    # Return a set to get unique emails
    return set(emails)

def main():
    """Main function to run the scraper."""
    try:
        target_url = input("Enter the full URL to scrape (e.g., http://books.toscrape.com): ")
        
        print("\nFetching page...")
        response = requests.get(target_url, timeout=5)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # --- Scrape and display links ---
        links = scrape_links(soup, target_url)
        if links:
            print(f"\n--- Found {len(links)} Unique Links ---")
            for link in sorted(links):
                print(link)
        else:
            print("\nNo links were found.")
            
        # --- Scrape and display emails ---
        emails = scrape_emails(soup)
        if emails:
            print(f"\n--- Found {len(emails)} Unique Emails ---")
            for email in sorted(emails):
                print(email)
        else:
            print("\nNo email addresses were found.")

    except requests.exceptions.RequestException as e:
        print(f"Error: Could not fetch the URL. {e}")
    except KeyboardInterrupt:
        print("\nScraping stopped by user.")
        sys.exit()

if __name__ == "__main__":
    main()
