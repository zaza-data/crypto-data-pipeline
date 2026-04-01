# Extraction, transformation et sauvegarde des données dans un seul fichier

def run_pipeline():
   
    import requests
    import pandas as pd
    import psycopg2
    from datetime import datetime

    # 1. Extraction
    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": "bitcoin,ethereum",
        "vs_currencies": "eur",
        "include_24hr_vol": "true"
    }

    response = requests.get(url, params=params)
    data = response.json()

    extraction_time = datetime.now() # Date d'extraction des données

    for crypto in data:
        data[crypto]["event_timestamp"] = extraction_time

    print("Extraction OK")

    # 2. Transformation
    records = []

    for crypto, values in data.items():
        records.append({
            "crypto": crypto,
            "price_eur": float(values["eur"]),
            "volume_24h": float(values["eur_24h_vol"]),
            "event_timestamp": pd.to_datetime(values["event_timestamp"])
        })

    df = pd.DataFrame(records)

    print("Transformation OK")


    # 3. Load vers PostgreSQL

        # Connexion à la base de données
    conn = psycopg2.connect(
        dbname="crypto_db",
        user="postgres",
        password="postgresql",
        host="host.docker.internal", #remplacé de localhost car localhost = le conteneur Airflow lui-même et donc Airflow ne trouve pas ma base -- cela permet à Docker d’accéder à mon PC (host)
        port="5432"
    )

    cursor = conn.cursor()

        # Insertion des données à la base de données
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO crypto_prices (crypto, price_eur, volume_24h, event_timestamp)
            VALUES (%s, %s, %s, %s)
        """, (row["crypto"], row["price_eur"], row["volume_24h"], row["event_timestamp"]))

    conn.commit()
    cursor.close()
    conn.close()

    print("Pipeline executed successfully")
