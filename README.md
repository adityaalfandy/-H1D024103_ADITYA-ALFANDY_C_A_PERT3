# Penjelasan Kode Program Fuzzy Logic Menggunakan Python (scikit-fuzzy)

Output Program

![Kasus 1](gambarkasus1.png)
![Kasus 2](gambarkasus2.png)

Dokumen ini berisi penjelasan struktur dan fungsi dari kode program yang mengimplementasikan **Fuzzy Logic Mamdani** menggunakan library **scikit-fuzzy** pada Python.

Penjelasan difokuskan pada bagian kode dan fungsi setiap baris atau blok program.

---

# Import Library

```python
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
```

Penjelasan:

import numpy as np
Digunakan untuk membuat rentang nilai numerik (array), misalnya:

np.arange(0,101)

import skfuzzy as fuzz
Digunakan untuk membuat fungsi keanggotaan fuzzy seperti:

trapmf (trapesium)
trimf (segitiga)

from skfuzzy import control as ctrl
Digunakan untuk membuat sistem kontrol fuzzy seperti:

Antecedent
Consequent
Rule
ControlSystem

---

# Pembuatan Variabel Fuzzy

Contoh:

```python
barang_terjual = ctrl.Antecedent(np.arange(0,101), 'barang terjual')
```

Penjelasan:

ctrl.Antecedent
Digunakan untuk membuat variabel input fuzzy.

np.arange(0,101)
Menentukan domain atau rentang nilai variabel.

'barang terjual'
Nama variabel fuzzy yang akan digunakan dalam rule.

---

Contoh output:

```python
stok_makanan = ctrl.Consequent(np.arange(0,1001), 'stok makanan')
```

Penjelasan:

ctrl.Consequent
Digunakan untuk membuat variabel output fuzzy.

---

# Pembuatan Himpunan Fuzzy (Membership Function)

## Fungsi Trapesium

```python
barang_terjual['Rendah'] = fuzz.trapmf(
    barang_terjual.universe,
    [0, 0, 0, 40]
)
```

Penjelasan:

trapmf = Trapezoidal Membership Function

Parameter:

[a, b, c, d]

a = titik mulai
b = awal plateau
c = akhir plateau
d = titik akhir

---

## Fungsi Segitiga

```python
barang_terjual['Sedang'] = fuzz.trimf(
    barang_terjual.universe,
    [30, 50, 70]
)
```

Penjelasan:

trimf = Triangular Membership Function

Parameter:

[a, b, c]

a = titik awal
b = puncak
c = titik akhir

---

# Operator Fuzzy

Dalam rule digunakan operator:

& = AND
| = OR

Contoh:

```python
barang_terjual['Tinggi'] & permintaan['Tinggi']
```

Penjelasan:

Operator AND digunakan untuk mengambil nilai minimum dari beberapa derajat keanggotaan.

---

# Pembuatan Rule Fuzzy

Contoh:

```python
aturan1 = ctrl.Rule(
    barang_terjual['Tinggi'] &
    permintaan['Tinggi'] &
    harga_peritem['Murah'] &
    profit['Banyak'],
    stok_makanan['Banyak']
)
```

Penjelasan:

ctrl.Rule
Digunakan untuk membuat aturan fuzzy.

Bagian pertama:

Disebut antecedent (kondisi).

Bagian kedua:

Disebut consequent (hasil).

Struktur umum:

IF kondisi
THEN hasil

---

# Pembuatan Sistem Fuzzy

```python
engine = ctrl.ControlSystem([
    aturan1,
    aturan2,
    aturan3
])
```

Penjelasan:

ControlSystem
Digunakan untuk menggabungkan semua rule menjadi satu sistem fuzzy.

---

# Pembuatan Simulasi

```python
system = ctrl.ControlSystemSimulation(engine)
```

Penjelasan:

ControlSystemSimulation
Digunakan untuk menjalankan sistem fuzzy dan melakukan perhitungan.

---

# Input Nilai

Contoh:

```python
system.input['barang terjual'] = 80
system.input['permintaan'] = 255
system.input['harga per item'] = 25000
system.input['profit'] = 3500000
```

Penjelasan:

system.input
Digunakan untuk memasukkan nilai numerik ke variabel fuzzy.

Nilai ini akan digunakan pada proses:

Fuzzifikasi
Inferensi
Defuzzifikasi

---

# Proses Perhitungan

```python
system.compute()
```

Penjelasan:

compute()
Digunakan untuk menjalankan seluruh proses fuzzy, yaitu:

1. Fuzzifikasi
2. Inferensi
3. Agregasi
4. Defuzzifikasi

---

# Menampilkan Grafik

```python
stok_makanan.view(sim=system)
```

Penjelasan:

view()
Digunakan untuk menampilkan grafik hasil fuzzy.

Grafik menunjukkan:

* Membership function
* Area hasil rule
* Titik hasil defuzzifikasi

---

# Menampilkan Output

```python
print(system.output['stok makanan'])
```

Penjelasan:

system.output
Digunakan untuk mengambil nilai hasil defuzzifikasi.

Nilai ini disebut:

crisp value

---

# Menahan Program Agar Tidak Langsung Tertutup

```python
input("Tekan ENTER untuk menutup grafik dan mengakhiri program...")
```

Penjelasan:

Digunakan agar jendela program tidak langsung tertutup setelah grafik muncul.

Program akan berhenti sampai pengguna menekan tombol ENTER.

---