import os
import requests
from urllib.parse import urlparse
from tqdm import tqdm
import time

def download_file(url, folder, delay=1):
    """Download a single file with progress tracking"""
    os.makedirs(folder, exist_ok=True)

    filename = os.path.basename(urlparse(url).path)
    if not filename:
        return False

    filepath = os.path.join(folder, filename)

    try:
        # Check if file already exists
        if os.path.exists(filepath):
            return False

        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()

        total_size = int(response.headers.get('content-length', 0))
        
        with open(filepath, "wb") as f:
            for chunk in tqdm(response.iter_content(1024), 
                            total=total_size//1024, 
                            unit='KB', 
                            desc=filename,
                            leave=False):
                if chunk:
                    f.write(chunk)
        
        time.sleep(delay)
        return True

    except Exception as e:
        return False

def download_html(url, folder, soup, delay=1):
    """Download HTML content with updated local paths"""
    os.makedirs(folder, exist_ok=True)

    parsed_url = urlparse(url)
    filename = "index.html" if parsed_url.path == "/" or not parsed_url.path else os.path.basename(parsed_url.path)
    if not filename.endswith('.html') and not filename.endswith('.htm'):
        filename += ".html"

    filepath = os.path.join(folder, filename)

    try:
        with open(filepath, "w", encoding='utf-8') as f:
            f.write(str(soup))
        
        time.sleep(delay)
        return True
    except Exception as e:
        return False
