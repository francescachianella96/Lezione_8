import matplotlib.pyplot as plt

categorie = ['a', 'b', 'c']
valori = [5, 7, 3]
plt.bar(categorie, valori, color='skyblue')
plt.title('Esempio grafico a barre')
plt.show()

valori = [40, 35, 25]
etichette = ['Prodotto A', 'Prodotto B', 'Prodotto C']
plt.pie(valori, labels=etichette, autopct='%1.1f%%')
plt.title('Quote di mercato')
plt.show()

x = [1, 2, 3, 4, 5]
y = [1, 4, 6, 8, 10]
plt.fill_between(x, y, color='lightblue', alpha=0.6)
plt.plot(x, y, color='blue')
plt.title('Grafico ad area')
plt.show()


dati = [22, 25, 29, 30, ...]
plt.hist(dati, bins=5, color='skyblue', edgecolor='black')
plt.title('Distribuzione Età')
plt.xlabel('Età')
plt.ylabel('Frequenza')
plt.show()


dati = [22, 25, 29, 30, ...]
plt.hist(dati, bins=5, color='skyblue', edgecolor='black')
plt.title('Distribuzione Età')
plt.xlabel('Età')
plt.ylabel('Frequenza')
plt.show()

x = [5, 7, 8, ...]
y = [99, 86, ...]
plt.scatter(x, y, color='red', marker='o')
plt.title('Altezza e Peso')
plt.xlabel('Altezza')
plt.ylabel('Peso')
plt.show()