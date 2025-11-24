# SF-Renting - Apartment Listing Scraper

A Python-based web scraping tool that automatically collects apartment rental listings from a Zillow clone website and submits them to a Google Form for easy data collection and analysis.

## Features

- **Web Scraping**: Extracts apartment listings including price, address, and property links
- **Automated Form Submission**: Automatically fills and submits data to Google Sheets via Google Forms
- **Selenium Integration**: Handles dynamic web interactions and form submissions
- **BeautifulSoup Parsing**: Efficiently parses HTML content for data extraction

## Prerequisites

Before running this project, ensure you have the following installed:

- Python 3.7 or higher
- Chrome browser (for Selenium WebDriver)
- ChromeDriver (compatible with your Chrome version)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd SF-Renting
```

2. Create a virtual environment (recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Required Dependencies

```
beautifulsoup4
requests
selenium
```

## Usage

1. Ensure ChromeDriver is installed and accessible in your system PATH

2. Run the main script:
```bash
python main.py
```

3. The script will:
   - Scrape apartment listings from the target website
   - Extract price, address, and link information
   - Automatically fill and submit each listing to the Google Form
   - Navigate through multiple form submissions

## Project Structure

```
SF-Renting/
│
├── BS4.py              # BeautifulSoup scraper class
├── Selenium.py         # Selenium automation class
├── main.py             # Main execution script
├── .gitignore          # Git ignore file
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
```

## How It Works

### 1. Web Scraping (BS4.py)
The `BS4` class uses BeautifulSoup and requests to:
- Fetch HTML content from the target website
- Parse the HTML to extract apartment listings
- Return structured data (price, address, link) for each listing

### 2. Form Automation (Selenium.py)
The `Selenium` class uses Selenium WebDriver to:
- Open the Google Form in Chrome
- Fill in apartment details (address, price, link)
- Submit the form automatically
- Navigate to submit additional entries

### 3. Main Execution (main.py)
Orchestrates the entire workflow:
- Creates instances of scraper and automation classes
- Retrieves apartment data
- Submits each listing to the Google Form

## Configuration

To use this project with your own Google Form:

1. Open `Selenium.py`
2. Replace the Google Form URL with your own form URL
3. Update the CSS selectors if your form structure is different
4. Ensure your form has three fields: address, price, and link

## Limitations

- The scraper is designed for a specific website structure (Zillow clone)
- CSS selectors may need updating if the target website changes
- Requires an active internet connection
- Chrome browser must be installed for Selenium automation

## Troubleshooting

### ChromeDriver Issues
- Ensure ChromeDriver version matches your Chrome browser version
- Download ChromeDriver from: https://chromedriver.chromium.org/

### Selector Not Found
- Website structure may have changed
- Update CSS selectors in `Selenium.py` and `BS4.py`

### Timeout Errors
- Increase wait time in Selenium initialization (default is 10 seconds)
- Check your internet connection

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 SF-Renting Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Disclaimer

This tool is for educational purposes only. Always ensure you have permission to scrape websites and respect their robots.txt file and terms of service.

## Author

Created as part of a Python web scraping and automation project.

## Acknowledgments

- BeautifulSoup4 for HTML parsing
- Selenium for web automation
- Target website for providing practice data
