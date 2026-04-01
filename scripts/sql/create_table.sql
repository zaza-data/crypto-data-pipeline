-- Création de la table crypto_prices pour stocker les données transformées

CREATE TABLE crypto_prices (
    id SERIAL PRIMARY KEY,
    crypto VARCHAR(50),
    price_eur DOUBLE PRECISION,
    volume_24h DOUBLE PRECISION,
    event_timestamp TIMESTAMP,
    ingestion_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

select * from crypto_prices;

delete from crypto_prices;