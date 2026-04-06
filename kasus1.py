import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Menyiapkan himpunan Fuzzy
barang_terjual = ctrl.Antecedent(np.arange(0,101), 'barang terjual')
permintaan = ctrl.Antecedent(np.arange(0,301), 'permintaan')
harga_peritem = ctrl.Antecedent(np.arange(0,100001), 'harga per item')
profit = ctrl.Antecedent(np.arange(0,4000001), 'profit')
stok_makanan = ctrl.Consequent(np.arange(0,1001), 'stok makanan')

# Barang terjual
barang_terjual['Rendah'] = fuzz.trapmf(barang_terjual.universe, [0, 0, 0, 40])
barang_terjual['Sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['Tinggi'] = fuzz.trapmf(barang_terjual.universe, [60, 100, 100, 100])

# Permintaan
permintaan['Rendah'] = fuzz.trapmf(permintaan.universe, [0, 0, 0, 100])
permintaan['Sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['Tinggi'] = fuzz.trapmf(permintaan.universe, [200, 300, 300, 300])

# Harga per item
harga_peritem['Murah'] = fuzz.trapmf(harga_peritem.universe, [0, 0, 0, 40000])
harga_peritem['Sedang'] = fuzz.trimf(harga_peritem.universe, [30000, 50000, 80000])
harga_peritem['Mahal'] = fuzz.trapmf(harga_peritem.universe, [60000, 100000, 100000, 100000])

# Profit
profit['Rendah'] = fuzz.trapmf(profit.universe, [0, 0, 0, 1000000])
profit['Sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['Banyak'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

# Stok makanan
stok_makanan['Sedang'] = fuzz.trimf(stok_makanan.universe, [100, 500, 900])
stok_makanan['Banyak'] = fuzz.trapmf(stok_makanan.universe, [600, 1000, 1000, 1000])

#aturan fuzzy
aturan1 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Tinggi'] & harga_peritem['Murah'] & profit['Banyak'], stok_makanan['Banyak'])
aturan2 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Tinggi'] & harga_peritem['Murah'] & profit['Sedang'], stok_makanan['Sedang'])
aturan3 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Sedang'] & harga_peritem['Murah'] & profit['Sedang'], stok_makanan['Sedang'])
aturan4 = ctrl.Rule(barang_terjual['Sedang'] & permintaan['Tinggi'] & harga_peritem['Murah'] & profit['Sedang'], stok_makanan['Sedang'])
aturan5 = ctrl.Rule(barang_terjual['Sedang'] & permintaan['Tinggi'] & harga_peritem['Murah'] & profit['Banyak'], stok_makanan['Banyak'])
aturan6 = ctrl.Rule(barang_terjual['Rendah'] & permintaan['Rendah'] & harga_peritem['Sedang'] & profit['Sedang'], stok_makanan['Sedang'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6])
system = ctrl.ControlSystemSimulation(engine)

system.input['barang terjual'] = 80
system.input['permintaan'] = 255
system.input['harga per item'] = 25000
system.input['profit'] = 3500000

system.compute()
stok_makanan.view(sim=system)
print(system.output['stok makanan'])
input("Tekan ENTER untuk menutup grafik dan mengakhiri program...")
