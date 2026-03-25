from playwright.sync_api import sync_playwright
from database import init_db,insert_quote





def scrape_quot():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        page=browser.new_page()
        page.goto("https://quotes.toscrape.com")
        while True:
            quotes=page.locator(".quote")
            count=quotes.count()
            for i in range(count):
                text=quotes.nth(i).locator(".text").inner_text()
                author=quotes.nth(i).locator(".author").inner_text()
                print(text,"-",author)
                insert_quote(text,author)
                next_btn=page.locator("li.next>a")
            if next_btn.count()==0:
                break
        
            next_btn.click()
        browser.close()    
    

if __name__=="__main__":
    scrape_quot()

