from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin, urlparse
from tqdm import tqdm
import time

visited = set()

def crawl(url, base_domain, delay=1):
    """Crawl website and collect internal links"""
    links = []
    if url in visited:
        return links

    visited.add(url)

    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "lxml")

        for tag in soup.find_all("a", href=True):
            link = urljoin(url, tag["href"])
            if urlparse(link).netloc == base_domain:
                links.append(link)
                
        time.sleep(delay)  # Polite delay

    except Exception as e:
        print(f"\n❌ Error crawling {url}: {e}")

    return links

def extract_images(soup, base_url):
    """Extract all image URLs from soup"""
    images = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src:
            images.append(urljoin(base_url, src))
    return images

def extract_videos(soup, base_url):
    """Extract all video URLs from soup"""
    videos = []
    for video in soup.find_all("video"):
        src = video.get("src")
        if src:
            videos.append(urljoin(base_url, src))
    return videos

def extract_css(soup, base_url):
    """Extract all CSS URLs from soup"""
    css = []
    for link in soup.find_all("link", rel="stylesheet"):
        href = link.get("href")
        if href:
            css.append(urljoin(base_url, href))
    return css

def extract_js(soup, base_url):
    """Extract all JavaScript URLs from soup"""
    js = []
    for script in soup.find_all("script", src=True):
        src = script.get("src")
        if src:
            js.append(urljoin(base_url, src))
    return js
