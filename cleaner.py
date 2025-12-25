from bs4 import BeautifulSoup


def clean_html(html):
    """
    Extract meaningful text from documentation HTML.
    Removes navigation, scripts, styles, and footer content.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Remove scripts, styles, nav, footer, header, aside
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    # Get visible text
    text = soup.get_text(separator="\n")

    # Clean up whitespace
    lines = [line.strip() for line in text.splitlines()]
    cleaned_text = "\n".join([line for line in lines if line])

    return cleaned_text
