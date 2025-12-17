from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import json

# Find li element with data-uid value
def get_li_element_by_uid(d, uid):
    return d.find_element(By.CSS_SELECTOR, f"li[data-uid='{uid}']")

#Get branches' name
def get_title(d, uid):
    try:
        # Get the element
        element = get_li_element_by_uid(d, uid)
        # do recursive to find the children
        return element.find_element(By.CSS_SELECTOR, "span.k-in > a").text.strip() or element.find_element(By.CSS_SELECTOR, "span.k-in").text.strip()
    except Exception:
        print(f"element isn't found")

# Click expandable branch
def click_branch(d, uid):
    try:
        # Try to click the script
        d.execute_script("arguments[0].click();", get_li_element_by_uid(d, uid).find_element(By.CSS_SELECTOR, "a.hps-fragment"))
        time.sleep(1.0)
    except Exception:
        print(f"Branch is failed to click")
    

# Get content inside the branch
def get_content(d):
    try:
        # wait for half a second
        time.sleep(0.5)
        # find fragment.text to get its content
        f = d.find_element(By.CSS_SELECTOR, "fragment\\.text")
        # Return the HTML attribute and text attribute
        return {'html': f.get_attribute('innerHTML'), 'text': f.text.strip()} if f.text.strip() else None
    except Exception as e:
        print(f"Content not Found")
        return None

# Scrape the content
def scrape(d, uid):
    # Get the branche's name
    title = get_title(d, uid)
    print(f"• {title}")
    # put it inside dictionary
    node = {'title': title}
    
    # is it expandable?
    has_expand = bool(get_li_element_by_uid(d, uid).find_elements(By.CSS_SELECTOR, "span.k-plus, span.k-minus"))
    # Try to click the branch
    click_branch(d, uid)
    
    # if it's expandable,
    if has_expand:
        # Access it to find more children/branch
        children = [k.get_attribute('data-uid') for k in get_li_element_by_uid(d, uid).find_elements(By.CSS_SELECTOR, ":scope > ul > li")]
        # if the children exist, access recursively with scrape function to find more children, and put it in dictionary "node"
        if children:
            node['children'] = [scrape(d, k) for k in children]
    # if not
    else:
        # get the content inside the branch
        content = get_content(d)
        # if the content exist, put it in dictionary "node"
        if content:
            node['content'] = content
            print(f"  └─ {len(content['text'])} chars")
    
    return node

   
if __name__ == "__main__":
    # Hansard & House Papers based on the date
    URL = "https://www.parliament.nsw.gov.au/Hansard/Pages/HansardFull.aspx#/DateDisplay/HANSARD-1323879322-160378/HANSARD-1323879322-160369"
    
    opts = Options()
    opts.add_argument('--start-maximized')
    d = webdriver.Chrome(options=opts)
    
    try:
        # Go through the source
        d.get(URL)
        # Wait till the tree brances' appear
        WebDriverWait(d, 15).until(EC.presence_of_element_located((By.CSS_SELECTOR, "ul.k-treeview-lines")))
        time.sleep(2)
        
        # Do scraping
        roots = [r.get_attribute('data-uid') for r in d.find_elements(By.CSS_SELECTOR, "ul.k-treeview-lines > li")]
        tree = [scrape(d, uid) for uid in roots]
        
        # Save the result into json
        with open("tree_content.json", "w", encoding="utf-8") as f:
            json.dump(tree, f, indent=2, ensure_ascii=False)
        
    finally:
        # Quit the selenium scraping process
        d.quit()
