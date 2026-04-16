import requests
from bs4 import BeautifulSoup

# 1. Connect to the website
print("Connecting to quotes.toscrape.com...")
url = "http://quotes.toscrape.com"
response = requests.get(url)

# 2. Make the Soup
soup = BeautifulSoup(response.text, 'html.parser')


list_of_all_divs = soup.find_all('div', class_='quote')
print(f"Found {len(list_of_all_divs)} quotes. Processing...")

lines_to_save = []

# Using enumerate(list, 1) starts the counter at 1 automatically
for i, tag in enumerate(list_of_all_divs, 1):
    
    # We use .text instead of .get_text() - it's a shorter shorthand in BS4
    quote_text = tag.find('span', class_='text').text
    author_name = tag.find('small', class_='author').text
    
    # Format the string directly here to save the second loop
    formatted_line = f"{i}. {quote_text} - {author_name}\n"
    lines_to_save.append(formatted_line)

# --- SAVING THE FILE ---

# Added encoding='utf-8' to prevent crashes on special characters
with open('quotes.txt', 'w', encoding='utf-8') as f:
    f.writelines(lines_to_save)

print("Success! Check the 'quotes.txt' file.")