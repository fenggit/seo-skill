#!/usr/bin/env python3
"""Sync Google Search Central documentation into references/."""

from __future__ import annotations

import argparse
import re
import shutil
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from bs4.element import Tag

BASE_URL = "https://developers.google.com"
DOCS_URL = f"{BASE_URL}/search/docs"
DOCS_PREFIX = "/search/docs"
ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT_DIR = ROOT_DIR / "references"
REQUEST_TIMEOUT = 30
USER_AGENT = "seo-skill-sync/1.0"

DROP_SELECTORS = [
    "script",
    "style",
    "noscript",
    "svg",
    "button",
    "iframe",
    ".devsite-bookmark-link",
    ".devsite-page-rating",
    ".devsite-content-footer",
    ".devsite-article-footer",
    ".devsite-comment-action",
    ".devsite-recommendations",
    ".google-feedback",
    ".feedback-button",
    ".devsite-heading-link",
    ".devsite-tooltip",
    ".material-icons",
    ".material-symbols-outlined",
    ".yt-embed-placeholder",
]

ALLOWED_ATTRS = {
    "a": {"href"},
    "img": {"src", "alt"},
    "h2": {"id"},
    "h3": {"id"},
    "h4": {"id"},
    "h5": {"id"},
    "h6": {"id"},
    "table": set(),
    "thead": set(),
    "tbody": set(),
    "tr": set(),
    "th": set(),
    "td": set(),
    "code": set(),
    "pre": set(),
    "p": set(),
    "ul": set(),
    "ol": set(),
    "li": set(),
    "aside": set(),
    "blockquote": set(),
    "div": set(),
    "figure": set(),
    "figcaption": set(),
    "details": set(),
    "summary": set(),
    "strong": set(),
    "em": set(),
    "b": set(),
    "i": set(),
    "hr": set(),
    "br": set(),
}


@dataclass(frozen=True)
class DiscoveryResult:
    url: str
    links: set[str]


@dataclass(frozen=True)
class Page:
    canonical_url: str
    title: str
    last_updated: str
    body_html: str


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": USER_AGENT,
            "Accept-Language": "en",
        }
    )
    return session


def normalize_url(url: str | None) -> str | None:
    if not url:
        return None

    absolute = urljoin(BASE_URL, url)
    parsed = urlparse(absolute)
    if parsed.netloc != urlparse(BASE_URL).netloc:
        return None
    if not parsed.path.startswith(DOCS_PREFIX):
        return None

    path = parsed.path.rstrip("/") or DOCS_PREFIX
    return f"{BASE_URL}{path}"


def extract_links(soup: BeautifulSoup) -> set[str]:
    links: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        normalized = normalize_url(anchor.get("href"))
        if normalized:
            links.add(normalized)
    return links


def fetch_text(session: requests.Session, url: str) -> str:
    response = session.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.text


def discover_from_url(session: requests.Session, url: str) -> DiscoveryResult:
    html = fetch_text(session, url)
    soup = BeautifulSoup(html, "html.parser")
    return DiscoveryResult(url=url, links=extract_links(soup))


def discover_urls(workers: int, rounds: int) -> list[str]:
    session = make_session()
    discovered: set[str] = set()
    frontier: set[str] = {DOCS_URL}

    for _ in range(rounds):
        batch = sorted(frontier - discovered)
        if not batch:
            break

        new_links: set[str] = set()
        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_map = {
                executor.submit(discover_from_url, session, url): url for url in batch
            }
            for future in as_completed(future_map):
                result = future.result()
                discovered.add(result.url)
                new_links.update(result.links)

        frontier = new_links

    return sorted(discovered | frontier)


def find_last_updated(soup: BeautifulSoup) -> str:
    text = soup.get_text("\n", strip=True)
    match = re.search(r"Last updated\s+(\d{4}-\d{2}-\d{2}\s+UTC)\.", text)
    return match.group(1) if match else ""


def make_absolute_urls(node: Tag) -> None:
    for tag in node.find_all(href=True):
        href = tag.get("href")
        if href:
            tag["href"] = urljoin(BASE_URL, href)
    for tag in node.find_all(src=True):
        src = tag.get("src")
        if src:
            tag["src"] = urljoin(BASE_URL, src)


def sanitize_node(node: Tag) -> None:
    for selector in DROP_SELECTORS:
        for match in node.select(selector):
            match.decompose()

    for match in list(node.find_all(True)):
        if match is None or not getattr(match, "name", None):
            continue
        if match.get("aria-hidden") == "true":
            match.decompose()
            continue
        if match.name == "span":
            match.unwrap()
            continue
        if match.name == "div" and not match.get_text(" ", strip=True) and not match.find("img"):
            match.decompose()
            continue

        allowed = ALLOWED_ATTRS.get(match.name, set())
        sanitized = {}
        for key, value in list(match.attrs.items()):
            if key in allowed:
                sanitized[key] = value
        match.attrs = sanitized


def compact_blank_lines(html: str) -> str:
    html = re.sub(r"\n{3,}", "\n\n", html)
    return html.strip()


def extract_page(session: requests.Session, url: str) -> Page | None:
    html = fetch_text(session, url)
    soup = BeautifulSoup(html, "html.parser")

    canonical_link = soup.find("link", rel="canonical")
    canonical_url = normalize_url(canonical_link.get("href") if canonical_link else url)
    if not canonical_url:
        return None

    body = soup.select_one(".devsite-article-body")
    if body is None:
        return None

    body = BeautifulSoup(str(body), "html.parser").select_one(".devsite-article-body")
    if body is None:
        return None

    h1 = body.find("h1")
    title = h1.get_text(" ", strip=True) if h1 else canonical_url.rsplit("/", 1)[-1]
    if h1:
        h1.decompose()

    make_absolute_urls(body)
    sanitize_node(body)

    parts = []
    for child in body.contents:
        rendered = str(child).strip()
        if rendered:
            parts.append(rendered)

    body_html = compact_blank_lines("\n\n".join(parts))
    return Page(
        canonical_url=canonical_url,
        title=title,
        last_updated=find_last_updated(soup),
        body_html=body_html,
    )


def find_directory_pages(relative_paths: Iterable[str]) -> set[str]:
    rels = [path for path in relative_paths if path]
    directory_pages: set[str] = set()
    for rel in rels:
        prefix = f"{rel}/"
        if any(other.startswith(prefix) for other in rels if other != rel):
            directory_pages.add(rel)
    return directory_pages


def relative_doc_path(url: str) -> str:
    path = urlparse(url).path
    return path[len(DOCS_PREFIX) :].strip("/")


def output_path_for_url(url: str, directory_pages: set[str], output_dir: Path) -> Path:
    relative = relative_doc_path(url)
    if not relative:
        return output_dir / "index.md"
    if relative in directory_pages:
        return output_dir / relative / "index.md"
    return output_dir / f"{relative}.md"


def yaml_quote(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def render_markdown(page: Page) -> str:
    lines = [
        "---",
        f"source: {yaml_quote(page.canonical_url)}",
        f"title: {yaml_quote(page.title)}",
        f"last_updated: {yaml_quote(page.last_updated)}",
        f"fetched_at: {yaml_quote(str(date.today()))}",
        "---",
        "",
        f"# {page.title}",
        "",
        f"> Source: {page.canonical_url}",
    ]
    if page.last_updated:
        lines.append(f"> Last updated: {page.last_updated}")
    lines.extend(
        [
            f"> Fetched: {date.today()}",
            "",
            page.body_html,
            "",
        ]
    )
    return "\n".join(lines)


def write_pages(pages: dict[str, Page], output_dir: Path) -> None:
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    directory_pages = find_directory_pages(relative_doc_path(url) for url in pages)
    for url in sorted(pages):
        page = pages[url]
        path = output_path_for_url(url, directory_pages, output_dir)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_markdown(page), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync the latest Google Search Central documentation into references/.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR),
        help="Directory to write the mirrored documentation tree into.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=10,
        help="Number of concurrent HTTP workers.",
    )
    parser.add_argument(
        "--rounds",
        type=int,
        default=2,
        help="Discovery rounds to follow Google Search Central links.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Optional limit for fetched pages, useful for testing.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir = Path(args.output_dir).resolve()

    discovered_urls = discover_urls(workers=args.workers, rounds=args.rounds)
    if args.limit > 0:
        discovered_urls = discovered_urls[: args.limit]

    pages: dict[str, Page] = {}
    failures: list[tuple[str, str]] = []
    session = make_session()
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        future_map = {
            executor.submit(extract_page, session, url): url for url in discovered_urls
        }
        for future in as_completed(future_map):
            url = future_map[future]
            try:
                page = future.result()
            except Exception as exc:
                failures.append((url, str(exc)))
                continue
            if not page:
                continue
            pages[page.canonical_url] = page

    if not pages:
        raise SystemExit("No Google Search Central pages were fetched.")

    write_pages(pages, output_dir)
    print(f"Synced {len(pages)} pages into {output_dir}")
    if failures:
        print(f"Skipped {len(failures)} pages due to fetch errors:")
        for url, error in sorted(failures)[:20]:
            print(f"- {url}: {error}")


if __name__ == "__main__":
    main()
