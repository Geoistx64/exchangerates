import requests
from bs4 import BeautifulSoup
import sys
import io

# Set encoding to UTF-8 for terminal output
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def get_currency_rates():
    url = "https://bank.gov.ua/ua/markets/exchangerates"
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

    soup = BeautifulSoup(response.content, 'html.parser')
    table = soup.find('table', id='exchangeRates')
    
    if not table:
        print("Could not find the exchange rates table.")
        return []

    rates = []
    # The table body contains the actual rates
    tbody = table.find('tbody')
    if not tbody:
        return []

    for row in tbody.find_all('tr'):
        cols = row.find_all('td')
        if len(cols) >= 5:
            digital_code = cols[0].text.strip()
            letter_code = cols[1].text.strip()
            # cols[2] is quantity (units)
            currency_name = cols[3].text.strip()
            official_rate = cols[4].text.strip()
            
            rates.append({
                'digital_code': digital_code,
                'letter_code': letter_code,
                'name': currency_name,
                'rate': official_rate
            })
    
    return rates

def print_formatted_table(rates):
    # Header as per requirements
    header = "| Код цифровий | Код літерний | Назва валюти | Офіційний курс |"
    # Separator: roughly 74 chars to cover the header length and some content variance
    separator = "-" * 74
    
    print(header)
    print(separator)
    
    for rate in rates:
        # Widths: 12, 12, 20, 14 (padding included in the header)
        # We'll adjust to match the header exactly
        # "| Код цифровий |" -> 14 chars wide
        # "| Код літерний |" -> 14 chars wide
        # "| Назва валюти |" -> 14 chars wide
        # "| Офіційний курс |" -> 16 chars wide
        
        d_code = f" {rate['digital_code']:^12} "
        l_code = f" {rate['letter_code']:^12} "
        name = f" {rate['name']:<12} " # Name can be longer, we might need to truncate or expand
        # However, for the lab, let's keep it simple and try to fit.
        # If the name is too long, it will push the border. 
        # But let's use fixed widths for the first two and the last one.
        
        print(f"| {rate['digital_code']:^12} | {rate['letter_code']:^12} | {rate['name']:<20} | {rate['rate']:^14} |")

if __name__ == "__main__":
    rates = get_currency_rates()
    if rates:
        print_formatted_table(rates)
    else:
        print("No data found or error occurred.")
