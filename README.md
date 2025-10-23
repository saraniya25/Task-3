Web Scraper for News Headlines Objective

The goal of this project is to automatically scrape top news headlines from a public news website using Python. It demonstrates how to fetch data from the web, parse HTML, and store extracted information in a text file.

Overview

This project uses the requests and BeautifulSoup libraries to:

Fetch HTML content from a news website (e.g., BBC News).

Parse and extract news headlines from the page.

Save the scraped headlines into a .txt file for later viewing or analysis.

Tools & Libraries

Python 3

requests – to send HTTP requests and get web page data

BeautifulSoup (bs4) – to parse and extract specific HTML elements

Install the dependencies:

pip install requests beautifulsoup4

Project Structure Web_Scraper/ ├── news_scraper.py # Main Python script ├── headlines.txt # Output file containing scraped headlines └── README.md # Project documentation

How It Works

Fetch HTML – The script sends a GET request to a news site (e.g., BBC).

Parse HTML – BeautifulSoup parses

or <title> tags containing news headlines.
Clean & Store – Extracted text is cleaned and saved to headlines.txt.

Usage

Clone or download this repository.

Run the script:

python news_scraper.py

The script will create a headlines.txt file containing all scraped headlines.

Example output:

Global leaders meet for AI summit
Markets rally as inflation slows
New species discovered in the Amazon
SpaceX launches next-gen satellite
Deliverables

news_scraper.py — Python script for scraping headlines

headlines.txt — Output file with scraped data

README.md — Documentation of the project

Outcome

By completing this project, you’ll learn:

How to automate data collection using Python

How to parse and extract data from HTML pages

How to save extracted information into files

Possible Enhancements

Scrape from multiple news sites (e.g., The Hindu, Times of India)

Schedule the scraper to run daily using cron or Task Scheduler

Save headlines with timestamps or store them in a CSV file.
Saraniya P B.Tech Artificial Intelligence And Data Science
