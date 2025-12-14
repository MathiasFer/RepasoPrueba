import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL de Wikipedia
url = "https://en.wikipedia.org/wiki/List_of_Latin_phrases_(full)"

# User-Agent para obtener el HTML completo
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Descargar HTML
response = requests.get(url, headers=headers)
response.raise_for_status()

html = response.text

# Parsear HTML
soup = BeautifulSoup(html, "lxml")

# Encontrar todas las tablas de frases
tablas = soup.find_all("table", class_="wikitable")

datos = []

# Recorrer todas las tablas
for tabla in tablas:
    filas = tabla.find_all("tr")

    for fila in filas:
        columnas = fila.find_all("td")

        # 🔑 Solo filas con datos reales (evita encabezados)
        if len(columnas) == 3:
            latin = columnas[0].get_text(strip=True)
            translation = columnas[1].get_text(strip=True)
            notes = columnas[2].get_text(strip=True)

            datos.append([latin, translation, notes])

print(f"Frases extraídas: {len(datos)}")

# Crear DataFrame
df = pd.DataFrame(datos, columns=["Latin", "Translation", "Notes"])

# Guardar en Excel
archivo_salida = "latin_phrases.xlsx"
df.to_excel(archivo_salida, index=False)

print(f"Archivo '{archivo_salida}' creado correctamente")
