import re
from bs4 import BeautifulSoup

class BookParser:
    """
    Parses HTML content to extract book details.
    """

    @staticmethod
    def parse_book_listing(article):
        """
        Extracts basic details from a book article element on the listing page.
        """
        try:
            # Title
            h3 = article.find('h3')
            title = h3.find('a')['title'] if h3 and h3.find('a') else "Unknown"

            # Product Link
            link_tag = h3.find('a')
            product_link = link_tag['href'] if link_tag else None

            # Price
            price_div = article.find('div', class_='product_price')
            price_text = price_div.find('p', class_='price_color').text if price_div else "0.0"

            # Rating
            star_rating = article.find('p', class_='star-rating')
            rating_class = star_rating['class'][1] if star_rating and len(star_rating['class']) > 1 else "Zero"

            # Availability
            availability = price_div.find('p', class_='instock availability').text.strip() if price_div else "Unknown"

            return {
                "Title": title,
                "Price": price_text,
                "Rating": rating_class,
                "Availability": availability,
                "Product Link": product_link
            }
        except Exception as e:
            print(f"Error parsing book listing: {e}")
            return None

    @staticmethod
    def clean_price(price_str):
        """
        Cleans price string to float.
        """
        if not price_str:
            return None
        # Remove currency symbol and whitespace
        clean_str = re.sub(r'[^\d.]', '', price_str)
        try:
            return float(clean_str)
        except ValueError:
            return None

    @staticmethod
    def normalize_rating(rating_str):
        """
        Converts text rating to integer.
        """
        mapping = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5,
            "Zero": 0
        }
        return mapping.get(rating_str, None)

    @staticmethod
    def parse_detail_page(html_content, base_url):
        """
        Parses the detail page for more info like UPC, Description, Category.
        """
        soup = BeautifulSoup(html_content, 'html.parser')
        
        try:
            # Description
            # Description is usually in a p tag after the product_description div, but structure varies.
            # On books.toscrape, it's often the first p tag without class after the product_description header?
            # Actually, there is a div id="product_description" and the next sibling p tag is the description.
            desc_header = soup.find('div', id='product_description')
            description = desc_header.find_next_sibling('p').text if desc_header else "No description"

            # Category
            # Breadcrumb: Home > Books > Category > Title
            breadcrumb = soup.find('ul', class_='breadcrumb')
            category = "Unknown"
            if breadcrumb:
                links = breadcrumb.find_all('a')
                if len(links) >= 3:
                    category = links[2].text

            # UPC and other table data
            table = soup.find('table', class_='table table-striped')
            upc = "Unknown"
            if table:
                rows = table.find_all('tr')
                for row in rows:
                    th = row.find('th').text
                    if "UPC" in th:
                        upc = row.find('td').text
                        break
            
            return {
                "Description": description,
                "Category": category,
                "UPC": upc
            }

        except Exception as e:
            print(f"Error parsing detail page: {e}")
            return {}
