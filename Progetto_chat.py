# Parte 1

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Clienti
clienti = [
    {"nome": "Max", "eta": 28, "vip": True},
    {"nome": "Lando", "eta": 25, "vip": True},
    {"nome": "Mario", "eta": 40, "vip": False},
    {"nome": "Francesca", "eta": 29, "vip": False},
]

# Destinazioni
destinazioni = ["Roma", "Londra", "Tokyo", "Nairobi", "New York", "Miami", "Pechino", "Berlino", "Buenos Aires"]
prezzo_medio = [80, 150, 250, 120, 200, 180, 190, 110, 140]
prezzo_destinazioni = dict(zip(destinazioni, prezzo_medio))
continenti = dict(zip(destinazioni, ["Europa", "Europa", "Asia", "Africa", "America", "America", "Asia", "Europa", "America"]))

# Parte 2

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Clienti
class Cliente:
    def __init__(self, nome, eta, vip):
        self.nome = nome
        self.eta = eta
        self.vip = vip

class Viaggio:
    def __init__(self, destinazione, prezzo, durata):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.durata = durata

class Prenotazione:
    def __init__(self, cliente, viaggio):
        self.cliente = cliente
        self.viaggio = viaggio
    
    def costo(self):
        totale = self.viaggio.prezzo * self.viaggio.durata
        return totale * 0.9 if self.cliente.vip else totale

# Generiamo oggetti Viaggio
np.random.seed(42)
durate = np.random.randint(5, 15, len(destinazioni))
viaggi = [Viaggio(dest, prezzo_destinazioni[dest], dur) for dest, dur in zip(destinazioni, durate)]

# Generiamo Prenotazioni casuali
n_prenotazioni = 36
np.random.seed(10)
i_clienti = np.random.randint(0, len(clienti), n_prenotazioni)
i_viaggi = np.random.randint(0, len(viaggi), n_prenotazioni)

prenotazioni = [Prenotazione(clienti[i_clienti[i]], viaggi[i_viaggi[i]]) for i in range(n_prenotazioni)]

# Parte 3

np.random.seed(10)
prezzi_simulati = np.random.randint(200, 2000, 100)
print("Prezzo medio:", prezzi_simulati.mean())
print("Prezzo min/max:", prezzi_simulati.min(), "/", prezzi_simulati.max())
print("Deviazione standard:", round(prezzi_simulati.std(), 2))
print("Percentuale sopra media:", (prezzi_simulati > prezzi_simulati.mean()).mean() * 100, "%")

# Parte 4

# Creiamo DataFrame direttamente con list comprehension
giorni_partenza = pd.date_range("2025-12-01", periods=n_prenotazioni)
dati = [
    {
        "Nome": p.cliente.nome,
        "Destinazione": p.viaggio.destinazione,
        "Prezzo": p.viaggio.prezzo,
        "Durata": p.viaggio.durata,
        "Incasso": p.costo(),
        "Giorno partenza": giorno
    }
    for p, giorno in zip(prenotazioni, giorni_partenza)
]

df = pd.DataFrame(dati)
df["Continente"] = df["Destinazione"].map(continenti) 

# molto più efficiente

print("Incasso totale:", df["Incasso"].sum())
print("Incasso medio per destinazione:\n", df.groupby("Destinazione")["Incasso"].mean())
print("Top 3 destinazioni:", df["Destinazione"].value_counts().head(3))

# Parte 5

# Bar plot incasso per destinazione
df.groupby("Destinazione")["Incasso"].mean().plot(kind="bar", color="lightgreen", title="Incasso medio per destinazione")
plt.show()

# Line plot incasso giornaliero
df.groupby("Giorno partenza")["Incasso"].sum().plot(marker="o", title="Andamento giornaliero degli incassi")
plt.show()

# Pie plot percentuale vendite
df.groupby("Destinazione")["Incasso"].sum().plot(kind="pie", autopct="%1.1f%%", title="% vendite per destinazioni")
plt.ylabel("")  # per pulizia grafico
plt.show()

# Parte 6

# Raggruppamento per continenti
agg_continente = df.groupby("Continente").agg({
    "Incasso": "sum",
    "Durata": "mean"
}).reset_index()

agg_continente.to_csv("prenotazioni_analizzate.csv", index=False)
print(agg_continente)

# Parte 7

# Funzione top N clienti
def top_clienti(df, n):
    return df["Nome"].value_counts().head(n)

print("Top clienti:\n", top_clienti(df, 4))

# Grafico combinato incasso medio e durata media per cliente
df_clienti = df.groupby("Nome").agg({"Incasso": "mean", "Durata": "mean"})
fig, ax1 = plt.subplots()
ax1.bar(df_clienti.index, df_clienti["Incasso"], color="lightblue")
ax1.set_ylabel("Incasso medio")
ax2 = ax1.twinx()
ax2.plot(df_clienti.index, df_clienti["Durata"], color="red", marker="o")
ax2.set_ylabel("Durata media")
plt.title("Incasso medio e durata media per cliente")
plt.show()

