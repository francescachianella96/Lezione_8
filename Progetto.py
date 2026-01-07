# ---------------- Parte 1 – Variabili e Tipi di Dati --------------------

import numpy as np
import random

nome = "Mario"
eta = 25
saldo_conto = 100.50
stato_vip = True

destinazioni = ["Roma", "Londra", "Tokyo", "Nairobi", "New York", "Miami", "Pechino", "Berlino","Buenos Aires"]
prezzo_destinazioni = [80, 150, 250, 120, 200, 180, 190, 110, 140]

prezzo_medio_destinazioni = dict(zip(destinazioni, prezzo_destinazioni))

print (prezzo_medio_destinazioni)

# ---------------- Parte 2 – Variabili e Tipi di Dati --------------------

class Cliente:
    def __init__ (self, nome : str, eta : int, vip : bool):
        self.nome = nome
        self.eta = eta
        self.vip = vip

    def __str__(self):
        return f"Il cliente {self.nome} ha {self.eta} anni ed ha lo status vip" if self.vip else f"Il cliente {self.nome} ha {self.eta} anni ed è un cliente ordinario"
        
class Viaggio:
    def __init__ (self, destinazione: str, prezzo: float, durata: int):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.durata = durata
    
    def __str__(self) -> str:
        return f"destinazione: {self.destinazione} prezzo: {self.prezzo} durata: {self.durata}"


class Prenotazione:
    def __init__ (self, cliente : Cliente, viaggio : Viaggio):
        self.cliente = cliente
        self.viaggio = viaggio

    def costo (self):
        costo_viaggio : float = self.viaggio.prezzo * self.viaggio.durata
        if self.cliente.vip == True:
            costo_viaggio  *=0.9
        return costo_viaggio

    def dettagli(self) -> str:
        return f"""\nIl cliente {self.cliente.nome} 
        di {self.cliente.eta} anni
        ha prenotato un viaggio per {self.viaggio.destinazione}
        della durata di {self.viaggio.durata} giorni,
        con un costo complessivo di {self.costo()} €"""

# Generazione oggetti per simulazioni

viaggi = []
durata = np.random.randint(5, 15, 9)

for idx,k in enumerate(prezzo_medio_destinazioni.items(), start=0):
    viaggi.append(Viaggio(str(k[0]), float(k[1]), durata[idx]))

# print (viaggi[0].prezzo)
# check per ricordarmi come si estranno i valori da qui

clienti = [Cliente("Max", 28, True),
           Cliente("Lando", 25, True),
           Cliente("Mario", 40, False),
           Cliente("Francesca", 29, False)]

# print (clienti[0].nome)
# check per ricordarmi come si estranno i valori da qui

prenotazioni = []
np.random.seed(10)
i_cliente = np.random.randint(0,4,36)
np.random.seed(15)
i_viaggi = np.random.randint(0,9,36)

for i in range (0, 36):
    prenotazioni.append(Prenotazione(clienti[i_cliente[i]], viaggi[i_viaggi[i]]))

# print(prenotazioni[0].dettagli())
# check per ricordarmi come si estranno i valori da qui

# print ("Il database dovrà essere di", len(prenotazioni), "righe")

# ---------------- Parte 3 – Numpy --------------------

simulazioni = np.random.randint(200, 2000, 100)

np.random.seed(10)

print ("\nIl prezzo medio delle prenotazioni è:", simulazioni.mean())
print ("\nIl prezzo minimo prenotazioni è:", simulazioni.max(), "Il prezzo minimo è:", simulazioni.min(),)
print ("\nLa deviazione standard è:", (round(simulazioni.std(), 2)))

sopra_media = simulazioni > simulazioni.mean()
percentuale_sopra = (len(simulazioni[sopra_media]) / len(simulazioni))*100
print ("\nLa percentuale di prodotti sopra la media è:", percentuale_sopra, "%")

# ---------------- Parte 4 – Pandas --------------------

import pandas as pd

# Estraggo dalle prenotazioni le variabili che mi servono per il mio database

nome_cliente = [] 
destinazioni_clienti = []
prezzi = []
durate = []
incassi = []
giorno_partenza = pd.date_range("2025-12-01","2025-12-31", periods=36)

for p in (prenotazioni):
    nome_cliente.append(p.cliente.nome)
    destinazioni_clienti.append(p.viaggio.destinazione)
    prezzi.append(p.viaggio.prezzo)
    durate.append(p.viaggio.durata)
    incassi.append(p.costo())

dati = {"Nome":nome_cliente, "Destinazione":destinazioni_clienti, "Prezzo": prezzi, "Durata":durate, "Incasso":incassi, "Giorno partenza":giorno_partenza}

df = pd.DataFrame(dati)

incasso_totale = df["Incasso"].sum()
print ("\nL'incasso totale dell'agenzia per il mese di dicembre 2025 è stato di:", incasso_totale, "€")

citta = df.groupby("Destinazione")
incasso_citta = [round(citta["Incasso"].mean(),2)]
print ("\nL'incasso medio per le destinazioni relativo al mese di dicembre 2025 è il seguente:", incasso_citta)

conta = df["Destinazione"].value_counts()
print ("\nLe destinazioni più visitate sono:", conta.iloc[0:3])

# ---------------- Parte 5 – Matplotlib --------------------

import matplotlib.pyplot as plt

plt.bar(destinazioni, incasso_citta[0], color='lightgreen')
plt.title('Incasso per ogni destinazione')
plt.show()

plt.plot(giorno_partenza, incassi, marker = "o")
plt.title("Incasso giornaliero")
plt.xlabel("Data")
plt.ylabel("Incassi")
plt.show()

plt.pie(incasso_citta[0], labels=destinazioni, autopct='%1.1f%%')
plt.title('% di vendite per destinazioni')
plt.show()

# ---------------- Parte 6 – Analisi Avanzata --------------------

lista_continenti = ["Europa", "Europa", "Asia", "Africa", "America", "America", "Asia", "Europa", "America"]
continenti = dict(zip(destinazioni, lista_continenti))
colonna_continenti = []

for row in df.itertuples():
    for k,v in continenti.items():
        if row.Destinazione == k:
            colonna_continenti.append(v)
df.insert(1,"Continente",colonna_continenti)

gruppo_continenti = df.groupby("Continente")

dati_continenti = df.groupby("Continente").agg({
    "Incasso": "sum",
    "Durata" : "mean"
})

df_continenti = pd.DataFrame(dati_continenti)
df_continenti.to_csv("Prenotazioni_analizzate.csv")

# ---------------- Parte 7 – Estensioni --------------------

def clienti_attivi (df : pd.DataFrame, n : int):
    if n > len(clienti):
        raise Exception ("Il numero deve essere minore o uguale al numero di clienti nel database")
    sub = (df["Nome"].value_counts())
    print ("\nI top ", n, "viaggiatori sono:")
    for i in range (0, n):
        print (" - ", sub.index[i], "con ", sub.values[i], "viaggi")

clienti_attivi(df,4)

dati_clienti = df.groupby("Nome").agg({
    "Incasso": "mean",
    "Durata" : "mean"
})

plt.bar(dati_clienti.index, dati_clienti["Incasso"], color='lightblue')
plt.plot(dati_clienti.index, dati_clienti["Durata"], marker = "o")
plt.title('Incasso per ogni destinazione')
plt.xlabel("Clienti")
plt.ylabel("Media")
plt.show()


