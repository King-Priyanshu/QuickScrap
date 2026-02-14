#!/usr/bin/env python3
import os
import sys
import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup
from tqdm import tqdm
from colorama import init, Fore, Style

from robots_checker import allowed_to_scrape
from crawler import crawl, extract_images, extract_videos, extract_css, extract_js
from downloader import download_file, download_html

init(autoreset=True)

def print_header():
    """Print professional header"""
    print(Fore.CYAN + Style.BRIGHT + "="*60)
    print(Fore.CYAN + Style.BRIGHT + "          ETHICAL WEBSITE ARCHIVER")
    print(Fore.CYAN + Style.BRIGHT + "="*60)
    print(Fore.YELLOW + "Respects robots.txt | Polite Crawling | Organized Downloads")
    print(Fore.CYAN + Style.BRIGHT + "="*60)

def print_menu():
    """Print main menu"""
    print("\n" + Fore.GREEN + Style.BRIGHT + "AVAILABLE OPTIONS:")
    print(Fore.WHITE + "1. Full Website (HTML + CSS + JavaScript)")
    print(Fore.WHITE + "2. Images Only")
    print(Fore.WHITE + "3. Videos Only")
    print(Fore.WHITE + "4. Everything (All Assets)")
    print(Fore.WHITE + "5. Exit")
    print(Fore.CYAN + Style.BRIGHT + "-"*60)

def get_valid_url():
    """Get valid URL from user with proper validation"""
    while True:
        url = input(Fore.YELLOW + "\n🔗 Enter target website URL (e.g., https://example.com): ").strip()
        if url:
            try:
                # Clean and validate URL
                url = url.strip()
                
                # Remove any leading invalid prefix (like "203.") before http/https
                if 'http' in url.lower():
                    # Find the start of http/https
                    start_idx = url.lower().find('http')
                    url = url[start_idx:].strip()
                else:
                    # Remove any leading invalid characters
                    url = url.lstrip('0123456789.')
                    if not url.lower().startswith('http'):
                        url = "https://" + url
                
                # Parse and validate
                parsed = urlparse(url)
                if not parsed.scheme:
                    url = "https://" + url
                if not parsed.netloc:
                    print(Fore.RED + "❌ Error: Invalid domain name in URL")
                    continue
                
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    return url
                else:
                    print(Fore.RED + f"❌ Error: Website returned status code {response.status_code}")
            except Exception as e:
                print(Fore.RED + f"❌ Error: {e}")
        else:
            print(Fore.RED + "❌ Please enter a valid URL")

def get_download_path(url):
    """Generate download path from domain name"""
    parsed = urlparse(url)
    domain = parsed.netloc
    path = os.path.join("downloads", domain)
    return path

def main():
    print_header()
    
    if len(sys.argv) > 1:
        url = sys.argv[1]
        print(Fore.YELLOW + f"📌 Target URL from command line: {url}")
    else:
        url = get_valid_url()
    
    # Check robots.txt
    print(Fore.BLUE + "\n🔍 Checking robots.txt permissions...")
    if not allowed_to_scrape(url):
        print(Fore.RED + "❌ Scraping not allowed by robots.txt")
        return

    parsed_url = urlparse(url)
    base_domain = parsed_url.netloc
    
    print_menu()
    
    while True:
        choice = input(Fore.YELLOW + "\n📋 Select an option (1-5): ").strip()
        
        if choice == '5':
            print(Fore.CYAN + "\n👋 Exiting. Thank you for using the Ethical Website Archiver!")
            return
            
        if choice not in ['1', '2', '3', '4']:
            print(Fore.RED + "❌ Invalid choice. Please select 1-5.")
            continue
        
        download_path = get_download_path(url)
        print(Fore.GREEN + f"\n📥 Downloading to: {os.path.abspath(download_path)}")
        
        print(Fore.BLUE + "\n🚀 Starting crawler...")
        all_links = [url]
        for link in all_links:
            new_links = crawl(link, base_domain)
            for nl in new_links:
                if nl not in all_links:
                    all_links.append(nl)
        
        print(Fore.GREEN + f"✅ Found {len(all_links)} pages")
        
        print(Fore.BLUE + "\n📥 Starting downloads...")
        
        assets_downloaded = 0
        
        if choice in ['1', '4']:
            print(Fore.YELLOW + "\n📄 Downloading HTML files...")
        if choice == '2':
            print(Fore.YELLOW + "\n🖼 Downloading images...")
        if choice == '3':
            print(Fore.YELLOW + "\n🎥 Downloading videos...")
        if choice in ['1', '4']:
            print(Fore.YELLOW + "\n🎨 Downloading CSS files...")
            print(Fore.YELLOW + "🔧 Downloading JavaScript files...")
        
        for page_url in tqdm(all_links, desc="Processing pages", unit="page"):
            try:
                response = requests.get(page_url, timeout=5)
                soup = BeautifulSoup(response.text, "lxml")
                
                if choice in ['1', '4']:
                    success = download_html(page_url, os.path.join(download_path, "html"), soup)
                    if success:
                        assets_downloaded += 1
                
                if choice in ['2', '4']:
                    images = extract_images(soup, page_url)
                    for img_url in images:
                        if download_file(img_url, os.path.join(download_path, "images")):
                            assets_downloaded += 1
                
                if choice in ['3', '4']:
                    videos = extract_videos(soup, page_url)
                    for video_url in videos:
                        if download_file(video_url, os.path.join(download_path, "videos")):
                            assets_downloaded += 1
                
                if choice in ['1', '4']:
                    css_files = extract_css(soup, page_url)
                    for css_url in css_files:
                        if download_file(css_url, os.path.join(download_path, "css")):
                            assets_downloaded += 1
                    
                    js_files = extract_js(soup, page_url)
                    for js_url in js_files:
                        if download_file(js_url, os.path.join(download_path, "js")):
                            assets_downloaded += 1
                
            except Exception as e:
                continue
        
        print(Fore.GREEN + f"\n✅ Done! Downloaded {assets_downloaded} assets to {download_path}")
        print(Fore.CYAN + Style.BRIGHT + "\n💡 Remember to respect website terms of service and copyright laws!")
        break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\n⚠️ Operation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(Fore.RED + f"\n❌ Error: {e}")
        sys.exit(1)
