import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


def crawl_site(start_url, max_pages=20):
    """
    Crawl documentation pages starting from start_url.
    Only crawls pages within the same domain.
    """

    visited = set()
    to_visit = [start_url]
    pages_content = []

    base_domain = urlparse(start_url).netloc

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)

        if url in visited:
            continue

        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                continue

            soup = BeautifulSoup(response.text, "html.parser")

            # Store raw text for now (we'll clean later)
            pages_content.append({
                "url": url,
                "html": response.text
            })

            visited.add(url)

            # Find internal links
            for link in soup.find_all("a", href=True):
                href = link["href"]
                full_url = urljoin(url, href)

                parsed = urlparse(full_url)

                # Allow same main domain (instagram.com, wordpress.org, etc.)
                if base_domain in parsed.netloc and full_url not in visited:
                    if "#" not in full_url and full_url.startswith("http"):
                        to_visit.append(full_url)



        except Exception as e:
            print(f"Failed to fetch {url}: {e}")

    return pages_content
