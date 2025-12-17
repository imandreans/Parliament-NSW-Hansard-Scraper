# Parliament NSW Hansard Scraper

A web scraper that extracts the tree structure and content from the NSW Parliament Hansard pages using Selenium and BeautifulSoup.

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Installation

1. Clone or navigate to the project directory:
```bash
git clone https://github.com/imandreans/Parliament-NSW-Hansard-Scraper.git
```

2. Install dependencies using UV:
```bash
uv sync
```

This will install all required packages specified in `pyproject.toml`:
- `selenium>=4.38.0` - Web browser automation
- `webdriver-manager>=4.0.2` - Manages ChromeDriver
- `beautifulsoup4>=4.14.2` - HTML parsing
- `requests>=2.32.5` - HTTP requests

## Running the Program

Execute the scraper with UV:

```bash
uv run python main.py
```
