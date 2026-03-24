# 🎨 Rennes Museum Art Explorer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Tkinter](https://img.shields.io/badge/UI-Tkinter-lightgrey.svg)
![Requests](https://img.shields.io/badge/Library-Requests-red.svg)
![PIL](https://img.shields.io/badge/Library-Pillow-green.svg)

An automated tool to crawl, archive, and explore the "must-see" masterpieces from the **Musée des Beaux-Arts de Rennes**. This project consists of a sophisticated web crawler and an interactive desktop gallery.

---

## Features

### The Crawler (`crawler.py`)
* **Smart Scraping:** Uses `random-user-agent` to rotate headers, mimicking real browser behavior to avoid IP blocks.
* **Data Extraction:** Utilizes Regular Expressions (Regex) to parse artwork IDs, titles, artist names, and creation dates.
* **Asset Management:** Automatically downloads high-quality images and stores metadata using `pickle` for persistent local storage.
* **Robustness:** Includes error handling for network timeouts and missing data fields.

### The Gallery (`index.py`)
* **Interactive GUI:** Built with `Tkinter` for a clean, desktop-native experience.
* **Random Discovery:** Features a "Generate Artwork" engine that picks a random masterpiece from the local database.
* **Dynamic Display:** Automatically resizes images and updates metadata (Artist, Title, Date) on the fly.

## Tech Stack

| Category | Libraries / Tools |
| :--- | :--- |
| **Core** | Python 3.x |
| **Scraping** | `requests`, `re`, `urllib`, `random-user-agent` |
| **Data Storage** | `pickle`, `os`, `shutil` |
| **Interface** | `tkinter` |
| **Image Processing** | `Pillow (PIL)` |

## Project Structure
```text
├── crawler.py           # Scraping logic and data downloader
├── index.py             # Tkinter GUI application
├── info_oeuvre_rennes2  # Serialized metadata (generated after crawl)
└── test_py/             # Local storage for images and raw HTML
    └── Image/           # Downloaded artwork JPGs
