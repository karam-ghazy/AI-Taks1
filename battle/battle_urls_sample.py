
from urllib.parse import urlparse
from collections import Counter
import re


INPUT_FILE = "battle_urls_sample.txt"


def extract_domain(url: str) -> str | None:
    """Extract and normalize a valid domain from a URL."""

    url = url.strip()

    if not url:
        return None

    # Add a default scheme when it is missing.
    if "://" not in url:
        url = "http://" + url

    try:
        parsed = urlparse(url)

        # Extract hostname without port number.
        domain = parsed.hostname

        if not domain:
            return None

        # Normalize case and trailing dots.
        domain = domain.lower().rstrip(".")

        # Remove www. prefix only.
        if domain.startswith("www."):
            domain = domain[4:]

        if not domain:
            return None

        # Basic hostname validation.
        if len(domain) > 253:
            return None

        labels = domain.split(".")

        for label in labels:
            if (
                not label
                or len(label) > 63
                or not re.fullmatch(
                    r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
                    label
                )
            ):
                return None

        # Require at least one dot to avoid accepting plain words.
        if len(labels) < 2:
            return None

        return domain

    except (ValueError, UnicodeError):
        return None


def analyze_domains(file_path: str) -> Counter:
    """Read the file once and count domain frequencies."""

    domain_counter = Counter()

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            domain = extract_domain(line)

            if domain:
                domain_counter[domain] += 1

    return domain_counter


def main():
    try:
        counter = analyze_domains(INPUT_FILE)

        # Sort domains by frequency in descending order.
        sorted_domains = counter.most_common()

        print("\nDomain Frequency Analysis")
        print("=" * 45)
        print(f"{'Domain':<30} {'Count':>10}")
        print("-" * 45)

        for domain, count in sorted_domains:
            print(f"{domain:<30} {count:>10,}")

        print("-" * 45)
        print(f"Total unique domains: {len(counter):,}")
        print(f"Total valid URLs: {sum(counter.values()):,}")

    except FileNotFoundError:
        print(f"Error: File '{INPUT_FILE}' not found.")

    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
