# Metacritic Game Scraper

A Python web scraping project that automates the collection of ranked video game metadata from Metacritic and exports the results to a structured CSV dataset. It combines browser automation, HTML parsing and tabular data processing in a single data collection pipeline.

## Features

- Automates Chrome navigation using Selenium, including cookie consent dismissal and pagination.
- Parses rendered HTML with Beautiful Soup and the lxml parser.
- Collects up to 500 ranked games across a maximum of 21 catalogue pages.
- Builds a Pandas DataFrame for each page, handles missing fields, and exports unique records incrementally to CSV.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Selenium | Browser automation and page navigation |
| Beautiful Soup | HTML parsing and CSS-based extraction |
| lxml | HTML parsing backend |
| Pandas | Tabular data processing and CSV export |

## Requirements

- Python 3.11 or 3.12 is recommended for the pinned dependencies.
- Google Chrome and a compatible Chrome WebDriver (Selenium Manager can typically resolve the driver automatically).
- Internet access and a graphical desktop environment.

## Installation

Clone the repository and enter its root directory:

```bash
git clone https://github.com/AmirrezaBah/metacritic-game-scraper.git
cd metacritic-game-scraper
```

Create an isolated virtual environment:

```bash
python -m venv .venv
```

On Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install all required Python packages and check dependency consistency:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

All direct Python dependencies, including the lxml parser, are declared in `requirements.txt`.

## Usage

Run the script from the repository root:

```bash
python main.py
```

The script opens the Metacritic game catalogue in Chrome, dismisses the cookie prompt if present, extracts records per game card and navigates to the next page. It writes the results to `top_500_games_data.csv` in the working directory. An existing CSV is overwritten when the first page is successfully processed; subsequent pages are appended without repeated headers. Progress is printed to the console, and Chrome is closed when the script finishes or encounters an error. If a later page fails, previously exported rows remain available.

## Output schema

| Column | Description |
| --- | --- |
| Ranking | Position in the displayed catalogue |
| Title | Video game title |
| Description | Game description displayed on the catalogue page |
| Metascore | Numeric critic review score |
| Release Date | Release date as displayed by Metacritic |

The CSV is generated at runtime and is not included in the repository. The exact number of records and the rankings depend on the catalogue returned by the website.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | Browser initialization, page navigation, HTML extraction, DataFrame construction and CSV export |
| `requirements.txt` | Pinned versions of all direct Python dependencies |
| `.gitignore` | Git exclusion rules |

## Implementation notes and limitations

The script uses Selenium explicit waits for the optional cookie prompt, game records, and navigation, with a fixed delay between page requests. Records are parsed individually so that a missing description, release date, or score cannot misalign the data. Missing optional fields are exported as empty values; cards without a numeric ranking or title are skipped. Duplicate ranking/title pairs are excluded.

The scraper stops after 500 unique records or 21 pages. If the browser, pagination or parsing fails, an error or incomplete export message is printed instead of claiming a complete dataset. The CSS/XPath selectors still depend on Metacritic's website layout and may require future maintenance. The code does not bypass access restrictions or implement retry loops.

This is a site-specific educational data collection project, not a general-purpose scraping framework. Before running it, check the website's applicable terms and automated-access rules, and use it responsibly. Successful extraction from the current live website has not been validated.

## Author

Amirreza Bahmani
