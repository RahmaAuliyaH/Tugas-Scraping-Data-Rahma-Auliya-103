import requests
from bs4 import BeautifulSoup
import json
import csv

url = "https://books.toscrape.com/catalogue/shakespeares-sonnets_989/index.html"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1").text
    price = soup.find("p", class_="price_color").text
    stock = soup.find("p", class_="instock availability").text.strip()
    data_hasil = [{
        "judul": title,
        "harga": price,
        "stok": stock,
        "url_sumber": url
    }]
    # --- SIMPAN KE JSON ---
    with open("hasil_scraping.json", "w", encoding="utf-8") as f_json:
        json.dump(data_hasil, f_json, indent=4)

    # --- SIMPAN KE CSV ---
    with open("hasil_scraping.csv", "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.DictWriter(f_csv, fieldnames=data_hasil[0].keys())
        writer.writeheader()
        writer.writerows(data_hasil)

    print("Scraping Berhasil!")
    print(f"Data ditemukan: {title} - {price}")
    print("File hasil_scraping.json dan hasil_scraping.csv telah dibuat.")

else:
    print(f"Gagal koneksi. Status code: {response.status_code}")