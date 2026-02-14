# 🌐 QuickScrap: Ethical Website Archiver

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

A professional, responsible website archiving tool that respects robots.txt and implements polite rate limiting.

## Features

✅ **Ethical Crawling**: Respect robots.txt rules  
✅ **Polite Rate Limiting**: 1-second delay between requests  
✅ **Multiple Download Modes**:
- Full Website (HTML + CSS + JavaScript)
- Images Only  
- Videos Only
- Everything (All Assets)
✅ **Organized Storage**: Assets saved in structured folders
✅ **Progress Tracking**: Real-time download progress
✅ **Colorful CLI**: Professional, easy-to-use interface

## Installation

```bash
# Install required dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run with interactive menu
python main.py

# Or run with direct URL
python main.py https://example.com
```

### Interactive Menu

1. **Full Website**: Downloads HTML, CSS, and JavaScript files
2. **Images Only**: Extracts and downloads all images
3. **Videos Only**: Extracts and downloads all videos
4. **Everything**: Downloads all assets including HTML, CSS, JS, images, and videos
5. **Exit**: Quit the program

## Project Structure

```
QuickScrap/
├── main.py              # Main application with CLI UI
├── crawler.py           # Web crawling and content extraction
├── downloader.py        # File download functionality
├── robots_checker.py    # Robots.txt compliance check
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

## Download Organization

All downloads are saved in the `downloads/` directory with this structure:

```
downloads/
└── example.com/
    ├── html/            # HTML files
    ├── css/             # Stylesheet files
    ├── js/              # JavaScript files
    ├── images/          # Image files (jpg, png, gif, etc.)
    └── videos/          # Video files (mp4, webm, etc.)
```

## Ethical Guidelines

This tool is designed for responsible archiving. Please respect:

✅ Your own website  
✅ Public data that allows crawling  
✅ Sites where you have written permission  

❌ Do not bypass protections  
❌ Do not ignore rate limits  
❌ Do not download copyrighted material without permission  
❌ Do not access private data  

## Technical Details

- **Crawler**: BeautifulSoup4 + Requests
- **Parser**: LXML
- **Progress**: TQDM
- **Colors**: Colorama
- **Delay**: 1 second between requests

## Performance Tips

For large-scale archiving:
- Consider using Scrapy for faster, distributed crawling
- Use Playwright for JavaScript-rendered sites
- Adjust delay time based on server capacity

## License

This project is for educational and personal use. Respect all website terms of service and copyright laws.
