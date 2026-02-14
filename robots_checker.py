import requests
from urllib.parse import urljoin, urlparse
from robotexclusionrulesparser import RobotExclusionRulesParser

def allowed_to_scrape(base_url):
    """Check if scraping is allowed by robots.txt"""
    user_agent = "EthicalWebsiteArchiver/1.0"
    robots_url = urljoin(base_url, "/robots.txt")
    
    try:
        response = requests.get(robots_url, timeout=5)
        if response.status_code == 200:
            print("\n📜 robots.txt content:")
            print(response.text)
            
            # Parse robots.txt
            parser = RobotExclusionRulesParser()
            parser.parse(response.text)
            
            # Check if scraping is allowed
            path = urlparse(base_url).path
            if not path:
                path = "/"
            
            if not parser.is_allowed(user_agent, path):
                print("\n❌ Scraping not allowed by robots.txt")
                return False
            else:
                print("\n✅ Scraping allowed by robots.txt")
                return True
        else:
            print("\nℹ️ No valid robots.txt found (status code: {}) - proceeding with default permissions".format(response.status_code))
            return True
    except Exception as e:
        print("\nℹ️ Error accessing robots.txt: {} - proceeding with default permissions".format(e))
        return True
