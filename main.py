import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
from collections import Counter

# -----------------------------
# 1. SCRAPING
# -----------------------------
def scrapear_wikipedia():
    url = "https://en.wikipedia.org/wiki/List_of_Latin_phrases_(full)"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    html = requests.get(url, headers=headers).text
    soup = BeautifulSoup(html, "lxml")

    tablas = soup.find_all("table", class_="wikitable")
    datos = []

    for tabla in tablas:
        for fila in tabla.find_all("tr"):
            columnas = fila.find_all("td")
            if len(columnas) == 3:
                latin = columnas[0].get_text(strip=True)
                translation = columnas[1].get_text(strip=True)
                notes = columnas[2].get_text(strip=True)
                datos.append([latin, translation, notes])

    return datos


# -----------------------------
# 2. GUARDAR EXCEL
# -----------------------------
def guardar_excel(datos):
    df = pd.DataFrame(datos, columns=["Latin", "Translation", "Notes"])
    df.to_excel("latin_phrases.xlsx", index=False)


# -----------------------------
# 3. ANÁLISIS DE PALABRAS
# -----------------------------
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r"\[.*?\]", "", texto)
    texto = re.sub(r"[^a-z\s]", "", texto)
    return texto


def analizar_palabras(datos):
    texto_latin = ""
    texto_ingles = ""

    for latin, translation, notes in datos:
        texto_latin += " " + latin
        texto_ingles += " " + translation + " " + notes

    texto_latin = limpiar_texto(texto_latin)
    texto_ingles = limpiar_texto(texto_ingles)

    palabras_latin = texto_latin.split()
    palabras_ingles = texto_ingles.split()

    conteo_latin = Counter(palabras_latin)
    conteo_ingles = Counter(palabras_ingles)

    # Verbos comunes (simple, académico)
    verbos_ingles = {
        "be", "have", "do", "use", "make", "give", "take",
        "express", "mean", "refer", "denote", "indicate"
    }

    verbos_latin = {
        "esse", "habere", "facere", "dicere", "dare",
        "ire", "venire", "videre", "agere"
    }

    verbos_ingles_freq = {
        k: v for k, v in conteo_ingles.items() if k in verbos_ingles
    }

    verbos_latin_freq = {
        k: v for k, v in conteo_latin.items() if k in verbos_latin
    }

    print("\nPALABRAS MÁS FRECUENTES (LATÍN)")
    for palabra, freq in conteo_latin.most_common(10):
        print(palabra, "→", freq)

    print("\nPALABRAS MÁS FRECUENTES (INGLÉS)")
    for palabra, freq in conteo_ingles.most_common(10):
        print(palabra, "→", freq)

    print("\nVERBOS MÁS FRECUENTES (LATÍN)")
    for verbo, freq in verbos_latin_freq.items():
        print(verbo, "→", freq)

    print("\nVERBOS MÁS FRECUENTES (INGLÉS)")
    for verbo, freq in verbos_ingles_freq.items():
        print(verbo, "→", freq)


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    datos = scrapear_wikipedia()
    guardar_excel(datos)
    analizar_palabras(datos)
