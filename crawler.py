#!/usr/bin/python
# coding: utf8

import os
import requests
import re
import time
import pickle
import shutil
from PIL import Image
import urllib.parse
from urllib.request import urlopen
from random_user_agent.user_agent import UserAgent
from random_user_agent.params import SoftwareName, OperatingSystem

# Initialize artwork data storage
artwork_data = {}

# Get current working directory
current_path = os.path.abspath(os.getcwd())

# Configure user agent rotation for scraping
software_names = [SoftwareName.CHROME.value]
operating_systems = [OperatingSystem.WINDOWS.value, OperatingSystem.LINUX.value]

user_agent_rotator = UserAgent(software_names=software_names, operating_systems=operating_systems, limit=100)
user_agents = user_agent_rotator.get_user_agents()
user_agent = user_agent_rotator.get_random_user_agent()

requests_headers = {'User-Agent': user_agent}


def list_artworks():
    """Extract artwork identifiers and titles from the museum website."""
    print("--- Extracting artwork identifiers ---")
    url = 'https://mba.rennes.fr/fr/le-musee/les-incontournables-du-musee/'
    
    try:
        response = requests.get(url, headers=requests_headers, timeout=10)
        content = response.text
    except requests.RequestException as e:
        print(f"Error fetching URL: {e}")
        return

    # Extract titles and IDs using regex
    title_pattern = "data-titre=\"(.+?(?=\"))"
    id_pattern = "data-id=\"(.+?(?=\"))"
    
    titles = re.findall(title_pattern, content)
    artwork_ids = re.findall(id_pattern, content)

    # Remove first 10 entries (site navigation artifacts)
    artwork_ids = artwork_ids[10:]

    # Create artwork entries with URLs
    for i in range(min(len(artwork_ids), 999)):  # Limit to 999 artworks
        artwork_url = url + "fiche/" + titles[i] + '-' + artwork_ids[i]
        artwork_data[artwork_ids[i]] = {'url': artwork_url}

    # Save artwork data
    with open('info_oeuvre_rennes', 'wb') as output:
        pickle.dump(artwork_data, output)


def scrape_urls():
    """Fetch HTML content for each artwork."""
    with open('info_oeuvre_rennes', 'rb') as output:
        artwork_data = pickle.load(output)

    print("--- Fetching artwork pages ---")
    
    if not os.path.exists('test_py/'):
        os.mkdir('test_py/')

    for artwork_id in artwork_data.keys():
        # Uncomment to add delay: time.sleep(25)
        
        artwork_url = artwork_data[artwork_id]['url']

        try:
            response = requests.get(artwork_url, headers=requests_headers, timeout=10)
            content_no_newline = '%r' % response.text

            with open(current_path + '/test_py/numero_' + artwork_id + '_NoJump.txt', 'w', encoding='utf8') as file:
                file.write(content_no_newline)
        except requests.RequestException as e:
            print(f"Error fetching {artwork_url}: {e}")


def scrape_info():
    """Extract artwork information (title, artist, date, image)."""
    with open('info_oeuvre_rennes', 'rb') as output:
        artwork_data = pickle.load(output)

    print("--- Extracting artwork information ---")

    for artwork_id in artwork_data.keys():
        try:
            with open(current_path + '/test_py/numero_' + artwork_id + '_NoJump.txt', 'r', encoding='utf8') as file:
                content = file.read()
        except FileNotFoundError:
            print(f"File not found for artwork {artwork_id}")
            continue

        # Initialize artwork fields
        artwork_data[artwork_id]['title'] = ''
        artwork_data[artwork_id]['artist'] = ''
        artwork_data[artwork_id]['date'] = ''
        artwork_data[artwork_id]['image'] = ''

        # Extract title
        title_pattern = "id=\"fiche_titre\">(.+?(?=</div>))"
        titles = re.findall(title_pattern, content)

        for title in titles:
            try:
                artwork_data[artwork_id]['title'] = title.split(' - ')[1]
            except IndexError:
                artwork_data[artwork_id]['title'] = title

        # Extract artist
        artist_pattern = "<strong>(.+?(?=</strong>))"
        artists = re.findall(artist_pattern, content)

        if artists:
            artwork_data[artwork_id]['artist'] = artists[0]
        if artwork_data[artwork_id]['artist'] == '':
            artwork_data[artwork_id]['artist'] = 'Unknown'

        # Extract date
        date_pattern = '</em>, (.+?(?=</p>))'
        dates = re.findall(date_pattern, content)

        if dates:
            artwork_data[artwork_id]['date'] = dates[0]
        if artwork_data[artwork_id]['date'] == '':
            artwork_data[artwork_id]['date'] = 'Unknown'

        # Extract image URL
        image_pattern = "<div id=\"fiche_image\" class=\"col-md-6 col-xs-12\"><img src=\"(.+?(?=\"))"
        images = re.findall(image_pattern, content)

        if images:
            image_url = images[0]
            image_url = re.sub('&lt;/?[a-z]+&gt;', '', image_url)
            image_url = image_url.replace('&amp;', '&')
            artwork_data[artwork_id]['image'] = 'https://mba.rennes.fr' + image_url

    with open('info_oeuvre_rennes2', 'wb') as output:
        pickle.dump(artwork_data, output)


def scrape_images():
    """Download artwork images."""
    with open('info_oeuvre_rennes2', 'rb') as output:
        artwork_data = pickle.load(output)

    print("--- Downloading artwork images ---")
    
    if not os.path.exists('test_py/Image/'):
        os.makedirs('test_py/Image/')

    for artwork_id in artwork_data.keys():
        try:
            image_url = artwork_data[artwork_id]['image']
            
            if not image_url:
                print(f"No image URL for artwork {artwork_id}")
                continue
            
            print(f"Downloading: {image_url}")
            img_response = requests.get(image_url, stream=True, timeout=10)

            if img_response.status_code == 200:
                img_response.raw.decode_content = True

                output_path = current_path + '/test_py/Image/image_' + artwork_id + '.jpg'
                with open(output_path, 'wb') as image_file:
                    shutil.copyfileobj(img_response.raw, image_file)
                print(f"Successfully downloaded: {artwork_id}")
            else:
                print(f"Failed to download image for {artwork_id} (status code: {img_response.status_code})")
        except Exception as e:
            print(f"Error downloading image for {artwork_id}: {e}")


def scrape_museum():
    """Main function to orchestrate the scraping process."""
    list_artworks()
    scrape_urls()
    scrape_info()
    scrape_images()
