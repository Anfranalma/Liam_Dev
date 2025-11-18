import requests
from bs4 import BeautifulSoup
import json

# Constants
LOGIN_URL = "https://customsforge.com/?Login"
BASE_URL = "https://ignition4.customsforge.com"
USERNAME = "paskualaconca"
PASSWORD = "Spirit2012$"
SCRAPER_API_KEY = 'e9b83df122c3baeade76a7ae004d668e'
SCRAPER_API_ENDPOINT = 'https://api.scraperapi.com'

# Create a session to persist cookies
session = requests.Session()

def login():
    # Fetch login page to get CSRF token
    login_page = session.get(LOGIN_URL)
    soup = BeautifulSoup(login_page.content, 'html.parser')
    
    # Extract CSRF token (update name if different)
    csrf_token = soup.find('input', {'name': 'csrf_token'}).get('value', '')
    
    # Prepare login payload
    payload = {
        'username': USERNAME,
        'password': PASSWORD,
        'csrf_token': csrf_token
    }
    
    # Submit login request
    response = session.post(LOGIN_URL, data=payload)
    
    # Verify login success
    if response.status_code == 200 and "My Profile" in response.text:
        print("✅ Login successful")
        return True
    print("❌ Login failed")
    return False

def scrape_with_api():
    # Target page URL (replace with actual endpoint)
    target_url = f"{BASE_URL}/protected_content"
    
    # Prepare API request parameters
    params = {
        'api_key': SCRAPER_API_KEY,
        'url': target_url,
        'cookies': json.dumps(dict(session.cookies)),
        'render': 'true',
        'output_format': 'html'
    }
    
    # Send request through ScraperAPI
    response = requests.get(
        SCRAPER_API_ENDPOINT,
        params=params
    )
    
    if response.status_code == 200:
        print("📦 Scraping successful")
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract data - example: get all posts
        posts = soup.find_all('div', class_='post')
        for post in posts:
            title = post.find('h2').text.strip()
            print(f"📄 Post Title: {title}")
            
    else:
        print(f"⚠️ Scraping failed: {response.status_code}")

if __name__ == '__main__':
    if login():
        scrape_with_api()