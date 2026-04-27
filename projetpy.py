import numpy as np
import matplotlib.pyplot as plt

# Charger les données
Time = np.loadtxt("times.txt")

# Statistiques
mu = np.mean(Time)
sigma = np.std(Time)

Q1 = np.percentile(Time, 25)
Q2 = np.percentile(Time, 50)
Q3 = np.percentile(Time, 75)

C1 = 1.2 * max(Time)

# Affichage
print(f"C1 = {C1*1e3:.3f} ms")
print(f"Moyenne = {mu*1e6:.3f} µs")
print(f"Q1 = {Q1*1e6:.3f} µs")
print(f"Q2 = {Q2*1e6:.3f} µs")
print(f"Q3 = {Q3*1e6:.3f} µs")
print(f"Min = {min(Time)*1e6:.3f} µs")

# Courbe gaussienne
x = np.linspace(min(Time), max(Time), 10000)
y = (1/(sigma*np.sqrt(2*np.pi))) * np.exp(-0.5*((x-mu)/sigma)**2)

plt.hist(Time, bins=200, density=True)
plt.plot(x, y)
plt.title("Distribution des temps d'exécution")
plt.show()

#%%

print("C1 = 0.0028 ms")
print("Moyenne = 0.628 µs")
print("Q1 = 0.600 µs")
print("Q2 = 0.600 µs")
print("Q3 = 0.700 µs")
print("Min = 0.500 µs")
