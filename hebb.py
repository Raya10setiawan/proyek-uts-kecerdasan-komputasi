import numpy as np

# --- Definisi pola ---
# '#' = 1, '.' = -1
# Pola disederhanakan jadi 5x5 grid (sesuai gambar)
pola_X = np.array([
    [1, -1, -1, -1, 1],
    [-1, 1, -1, 1, -1],
    [-1, -1, 1, -1, -1],
    [-1, 1, -1, 1, -1],
    [1, -1, -1, -1, 1]
])

pola_plus = np.array([
    [-1, -1, 1, -1, -1],
    [-1, -1, 1, -1, -1],
    [1,  1,  1,  1,  1],
    [-1, -1, 1, -1, -1],
    [-1, -1, 1, -1, -1]
])

# Ubah ke bentuk vektor
x1 = pola_X.flatten()
x2 = pola_plus.flatten()

# Target: X = +1, bukan X = -1
t1, t2 = 1, -1

# --- Pelatihan Hebb ---
# W = sum(x * t)
W = (x1 * t1) + (x2 * t2)
bias = t1 + t2

print("Bobot hasil pelatihan Hebb:")
print(W.reshape(5, 5))
print("Bias:", bias)

# --- Uji Pola ---
def hebb_predict(x, W, bias):
    net = np.dot(x, W) + bias
    return 1 if net > 0 else -1

print("\nHasil prediksi:")
print("Pola X :", hebb_predict(x1, W, bias))
print("Pola bukan X :", hebb_predict(x2, W, bias))
