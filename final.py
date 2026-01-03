import requests
from bs4 import BeautifulSoup
import PySimpleGUI as sg


def scrape_website():
    data = requests.get("https://neumont.smartcatalogiq.com/en/2022-2023/catalog/academic-calendar/")
    html = BeautifulSoup(data.text, "html.parser")
    tables = html.find_all("table")
    text_list = []

    for table in tables:
        trs = table.find_all("tr")
        for tr in trs:
            contents = tr.text
            contents = contents.replace("\n", "\n")
            text_list.append(contents)

    return text_list


sg.theme("DarkTeal3")

# Define the layout
layout = [
    [sg.Text("Neumont Academic Calendar Scraper", font=("Helvetica", 16), justification="center")],
    [sg.Button("Scrape Website", size=(20, 2)), sg.Button("Save to File", size=(20, 2))],
    [sg.Output(size=(80, 20), key="-OUTPUT-")]
]

# Create the window
window = sg.Window("Neumont Calendar Scraper", layout, resizable=True)

# Event loop
while True:
    event, _ = window.read()

    if event == sg.WINDOW_CLOSED:
        break
    elif event == "Scrape Website":
        window["-OUTPUT-"].update("")  
        data_list = scrape_website()
        for item in data_list:
            print(item)
    elif event == "Save to File":
        window["-OUTPUT-"].update("")  
        data_list = scrape_website()
        with open("neumont_calendar.txt", "w") as file:
            for item in data_list:
                print(item, file=file)

window.close()
