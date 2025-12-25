import argparse
import json
from crawler import crawl_site
from cleaner import clean_html
from extractor import extract_modules, extract_submodules, consolidate_modules



def main():
    parser = argparse.ArgumentParser(description="Module Extraction AI Agent")
    parser.add_argument("--urls", nargs="+", required=True)
    args = parser.parse_args()

    for url in args.urls:
        print(f"\nProcessing: {url}")
        pages = crawl_site(url)

        cleaned_pages = []
        for page in pages:
            cleaned_pages.append({
                "url": page["url"],
                "text": clean_html(page["html"])
            })

        print("Extracting modules...")
        raw_modules = extract_modules(cleaned_pages)
        modules = consolidate_modules(raw_modules)

        results = []
        MAX_MODULES = 5  # free-tier safe

        for module in modules[:MAX_MODULES]:
            print(f"Processing module: {module}")
            data = extract_submodules(module, cleaned_pages)
            results.append(data)


        with open("output/sample_output.json", "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)

        print("Output written to output/sample_output.json")


if __name__ == "__main__":
    main()
