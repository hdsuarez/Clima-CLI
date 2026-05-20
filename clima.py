#CLIMA CLI
import requests

#pedir ciudad

ciudad = input("Ingrese el nombre de la ciudad: ")

#API GEOCCODING
#CONVIERTE LA CIUDAD EN COORDENADAS

url_geo = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es&format=json"

respuesta_geo = requests.get(url_geo)

datos_geo = respuesta_geo.json()

# VALIDAR CIUDAD
if "results" not in datos_geo:

    print("❌ Ciudad no encontrada")

else:

    # Coordenadas
    latitud = datos_geo["results"][0]["latitude"]
    longitud = datos_geo["results"][0]["longitude"]
    nombre_ciudad = datos_geo["results"][0]["name"]
    pais = datos_geo["results"][0]["country"]

    # -------------------------------
    # API CLIMA
    # -------------------------------
    url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={latitud}&longitude={longitud}&current_weather=true"

    respuesta_clima = requests.get(url_clima)

    datos_clima = respuesta_clima.json()

    temperatura = datos_clima["current_weather"]["temperature"]
    viento = datos_clima["current_weather"]["windspeed"]

    # -------------------------------
    # RESULTADO
    # -------------------------------
    print("\n🌤️ CLIMA ACTUAL")
    print(f"📍 Ciudad: {nombre_ciudad}, {pais}")
    print(f"🌡️ Temperatura: {temperatura}°C")
    print(f"💨 Viento: {viento} km/h")