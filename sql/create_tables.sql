CREATE TABLE gemeinden (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    land CHAR(2),
    kreis CHAR(2),
    gemeinde CHAR(3),
    name TEXT,
    flaeche_km2 REAL,
    einwohner_gesamt INTEGER,
    einwohner_maennlich INTEGER,
    einwohner_weiblich INTEGER,
    einwohner_dichte REAL,
    plz INTEGER,
    laengengrad REAL,
    breitengrad REAL,
    reisegebiet TEXT,
    verstaedterung TEXT
);
