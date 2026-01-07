import matplotlib.pyplot as plt
import pandas as pd

date = pd.date_range("2023-01-01", periods=6, freq="M")
valori = [10, 20, 15, 25, 30, 28]

plt.plot(date, valori, marker = "o")
plt.title("Vendite mensili")
plt.xlabel("Data")
plt.ylabel("Valori")
plt.show()

# plt.subplot(2,1,1)
# plt.plot([1,2,3], [1,4,9], color="red")


# plt.subplot(2,1,2)
# plt.plot([1,2,3], [1,2,3], color="blue")

# plt.show()

# fig, ax = plt.subplots(1,2)
# ax[0].plot([1,2,3], [1,4,9])
# ax[1].plot([1,2,3], [1,2,3])
# plt.show()