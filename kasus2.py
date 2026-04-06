import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Menyiapkan variabel Antecedent (Input) dan Consequent (Output)
kejelasan_info = ctrl.Antecedent(np.arange(0, 101), 'kejelasan_informasi')
kejelasan_syarat = ctrl.Antecedent(np.arange(0, 101), 'kejelasan_persyaratan')
kemampuan_petugas = ctrl.Antecedent(np.arange(0, 101), 'kemampuan_petugas')
ketersediaan_sarpras = ctrl.Antecedent(np.arange(0, 101), 'ketersediaan_sarpras')
kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401), 'kepuasan_pelayanan')

# 2. Himpunan Fuzzy - Kejelasan Informasi [cite: 81]
kejelasan_info['Tidak Memuaskan'] = fuzz.trapmf(kejelasan_info.universe, [0, 0, 60, 75])
kejelasan_info['Cukup Memuaskan'] = fuzz.trimf(kejelasan_info.universe, [60, 75, 90])
kejelasan_info['Memuaskan'] = fuzz.trapmf(kejelasan_info.universe, [75, 90, 100, 100])

# 3. Himpunan Fuzzy - Kejelasan Persyaratan [cite: 81]
kejelasan_syarat['Tidak Memuaskan'] = fuzz.trapmf(kejelasan_syarat.universe, [0, 0, 60, 75])
kejelasan_syarat['Cukup Memuaskan'] = fuzz.trimf(kejelasan_syarat.universe, [60, 75, 90])
kejelasan_syarat['Memuaskan'] = fuzz.trapmf(kejelasan_syarat.universe, [75, 90, 100, 100])

# 4. Himpunan Fuzzy - Kemampuan Petugas [cite: 81]
kemampuan_petugas['Tidak Memuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [0, 0, 60, 75])
kemampuan_petugas['Cukup Memuaskan'] = fuzz.trimf(kemampuan_petugas.universe, [60, 75, 90])
kemampuan_petugas['Memuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [75, 90, 100, 100])

# 5. Himpunan Fuzzy - Ketersediaan Sarpras [cite: 81]
ketersediaan_sarpras['Tidak Memuaskan'] = fuzz.trapmf(ketersediaan_sarpras.universe, [0, 0, 60, 75])
ketersediaan_sarpras['Cukup Memuaskan'] = fuzz.trimf(ketersediaan_sarpras.universe, [60, 75, 90])
ketersediaan_sarpras['Memuaskan'] = fuzz.trapmf(ketersediaan_sarpras.universe, [75, 90, 100, 100])

# 6. Himpunan Fuzzy - Kepuasan Pelayanan [cite: 81]
kepuasan_pelayanan['Tidak Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [0, 0, 50, 75])
kepuasan_pelayanan['Kurang Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [50, 75, 100, 150])
kepuasan_pelayanan['Cukup Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [100, 150, 250, 275])
kepuasan_pelayanan['Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [250, 275, 325, 350])
kepuasan_pelayanan['Sangat Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [325, 350, 400, 400])

# 7. Aturan Fuzzy [cite: 84-97]
r1 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Tidak Memuaskan'] & ketersediaan_sarpras['Tidak Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r2 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Tidak Memuaskan'] & ketersediaan_sarpras['Cukup Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r3 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Tidak Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r4 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Cukup Memuaskan'] & ketersediaan_sarpras['Tidak Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r5 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Cukup Memuaskan'] & ketersediaan_sarpras['Cukup Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r6 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Cukup Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Cukup Memuaskan'])
r7 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Tidak Memuaskan'], kepuasan_pelayanan['Tidak Memuaskan'])
r8 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Cukup Memuaskan'], kepuasan_pelayanan['Cukup Memuaskan'])
r9 = ctrl.Rule(kejelasan_info['Tidak Memuaskan'] & kejelasan_syarat['Tidak Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Cukup Memuaskan'])
r10 = ctrl.Rule(kejelasan_info['Cukup Memuaskan'] & kejelasan_syarat['Cukup Memuaskan'] & kemampuan_petugas['Cukup Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
r11 = ctrl.Rule(kejelasan_info['Cukup Memuaskan'] & kejelasan_syarat['Cukup Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
r12 = ctrl.Rule(kejelasan_info['Cukup Memuaskan'] & kejelasan_syarat['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Sangat Memuaskan'])
r13 = ctrl.Rule(kejelasan_info['Memuaskan'] & kejelasan_syarat['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpras['Memuaskan'], kepuasan_pelayanan['Sangat Memuaskan'])
r14 = ctrl.Rule(kejelasan_info['Cukup Memuaskan'] | kejelasan_syarat['Cukup Memuaskan'] | kemampuan_petugas['Tidak Memuaskan'] | ketersediaan_sarpras['Memuaskan'],kepuasan_pelayanan['Cukup Memuaskan'])
# 8. Engine & Simulasi
engine = ctrl.ControlSystem([r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14])
system = ctrl.ControlSystemSimulation(engine)

# 9. Input Nilai Sesuai Soal [cite: 98]
system.input['kejelasan_informasi'] = 80
system.input['kejelasan_persyaratan'] = 60
system.input['kemampuan_petugas'] = 50
system.input['ketersediaan_sarpras'] = 90



system.compute()
kepuasan_pelayanan.view(sim=system)
print(system.output['kepuasan_pelayanan'])
input("Tekan ENTER untuk menutup grafik dan mengakhiri program...")