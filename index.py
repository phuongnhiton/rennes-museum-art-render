#!/usr/bin/python
# coding: utf8

import tkinter as tk
from tkinter import Frame
import tkinter.font as font
import os
import random
import pickle
from PIL import ImageTk, Image
from crawler import scrape_museum

# Get current working directory
current_path = os.path.abspath(os.getcwd())

# Run museum scraper
scrape_museum()

# Load artwork data
with open('info_oeuvre_rennes2', 'rb') as output:
    artwork_data = pickle.load(output)

# Initialize image list
image_files = []

# Create main window
root = tk.Tk()
root.title("Art Gallery Generator - Beaux-Arts de Rennes")

# Create custom font
custom_font = font.Font(family='Lucida Grande')

# Create canvas for image display
canvas = tk.Canvas(root, width=500, height=500, bg='white')
canvas.pack()

# Create frames for layout
frame = tk.Frame(root, bg="white")
frame.place(relwidth=0.7, relheight=0.7, relx=0.1, rely=0.15)

info_frame = tk.Frame(root, bg="white")
info_frame.place(relwidth=0.3, relheight=0.3)

# Change to image directory and list files
image_path = current_path + "/test_py/Image/"
os.chdir(image_path)

for image_file in os.listdir(image_path):
    image_files.append(image_file)


def display_random_artwork():
    """Display a random artwork with its information."""
    global info_frame, root
    
    info_frame.destroy()
    info_frame = Frame(root, bg="white")
    info_frame.pack()

    # Select a random image
    random_image = random.choice(image_files)
    image_path_full = os.path.abspath(random_image)
    
    # Extract artwork ID from filename
    import re
    artwork_id = re.findall(r'\d+', random_image)[0]
    
    print(f"Displaying artwork: {random_image} with ID: {artwork_id}")

    # Get artwork information
    artwork_title = artwork_data[artwork_id]['title']
    artwork_artist = artwork_data[artwork_id]['artist']
    artwork_date = artwork_data[artwork_id]['date']

    print(f"Title: {artwork_title}")

    # Load and display image
    image = Image.open(image_path_full)
    image = image.resize((450, 450))
    photo_image = ImageTk.PhotoImage(image)
    
    label_image = tk.Label(image=photo_image)
    label_image.image = photo_image
    label_image.place(relwidth=0.7, relheight=0.7, relx=0.1, rely=0.1)

    # Display artwork information
    info_text = f"Title: {artwork_title}\nArtist: {artwork_artist}\nDate: {artwork_date}"
    label_info = tk.Label(info_frame, text=info_text, bg="white", font=custom_font)
    label_info.pack_forget()
    label_info.pack()


# Create button to generate random artwork
generate_button = tk.Button(root, text="Generate Artwork", padx=10, pady=5,
                            fg="white", bg="#263D58", command=display_random_artwork)

generate_button['font'] = custom_font
generate_button.pack()

root.mainloop()
