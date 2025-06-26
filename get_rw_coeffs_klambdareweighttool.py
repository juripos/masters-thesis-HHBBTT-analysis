import subprocess
from collections import defaultdict

mhh_bin_arr =[250.0, 270.0, 290.0, 310.0, 330.0, 350.0, 370.0, 390.0, 410.0, 430.0, 450.0, 490.0, 530.0, 570.0, 610.0, 650.0,700.0, 750.0, 800.0, 850.0, 900.0, 1000.0, 1200, 1400]
PtHHSyst_bin_arr = [0, 20, 40, 70, 100, 140, 200, 290, 2500]
CosStar_bin_arr = [0, 0.25, 0.5, 0.75, 1.0]

def get_arr_midpoints(arr):
    midpoints = [(arr[i]+arr[i+1])/2 for i in range(len(arr)-1)]
    return midpoints

mhh_bin_midpoints = get_arr_midpoints(mhh_bin_arr)
PtHHSyst_bin_midpoints = get_arr_midpoints(PtHHSyst_bin_arr)
CosStar_bin_midpoints = get_arr_midpoints(CosStar_bin_arr)

# Struktur: id → Dict[key: output]
results_by_id = defaultdict(dict)
# Struktur: id → Liste[(key, output)]
# results_by_id = defaultdict(list)

sample_ids = ["602744", "602745", "602746", "602747", "602748", "602749"]
coefficients_list = ["0 0 0 0 0.5", "0 0 0 0 1", "0 0 0 0 -0.5", "0 0 0.5 0 0", "0 0 1 0 0", "0 0 -0.5 0 0"]

processes = []
for id, coefficients in zip(sample_ids, coefficients_list):
    for mhh in mhh_bin_midpoints:
        for pt in PtHHSyst_bin_midpoints:
            for cos in CosStar_bin_midpoints:
                key = "{:.3f}__{:.3f}__{:.3f}".format(mhh, pt, cos)

                cmd = (f"python3 /home/fr/fr_jp342/klambdareweighttool/data/"
                       f"HEFTandSMEFTAcoefsmhhcospthh/ACoefs/GetAcoefsFromJson.py "
                       f"--json HEFT/Run2/ACoefs.json --mhh {mhh} --cos_star {cos} --pthh {pt} "
                       f"--poly chhh_ctth_ctthh_cggh_cgghh_NLO --EFT HEFT "
                       f"--coefficients {coefficients} --coefficients_ref 1 1 0 0 0"
                       f" | grep 'EFT weight' | awk '{{print substr($0, 14)}}'")

                # Start asynchronen Prozess mit Ausgabe in PIPE
                p = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                processes.append((id, key, p))

for id, key, p in processes:
    p.wait()
print("Processing done. Writing files...")

# Sammle Ausgaben synchron
for id, key, proc in processes:
    stdout, stderr = proc.communicate()
    if proc.returncode != 0:
        print(f"Fehler für {key} in ID {id}: {stderr.strip()}")
        result = "ERROR"
    else:
        result = stdout.strip()
    results_by_id[id][key] = result
    # results_by_id[id].append((key, result))

# Sortiere und schreibe in Dateien
for id in sample_ids:
    outputname = f"/home/fr/fr_jp342/my-hhbbtt-analysis-project/reweighting_inputs/{id}_3D_EFT.txt"
    with open(outputname, "w") as f_out:
        for mhh in mhh_bin_midpoints:
            for pt in PtHHSyst_bin_midpoints:
                for cos in CosStar_bin_midpoints:
                    key = "{:.3f}__{:.3f}__{:.3f}".format(mhh, pt, cos)
                    value = results_by_id[id][key]
                    # value = next(v for k, v in results_by_id[id] if k == key)
                    f_out.write(f"{key} {value}\n")

# Order of HEFT coefficients: chhh ctth ctthh cggh cgghh
# Run the follwoing command multiple times, to have the rw coeff for each bin
"python3 GetAcoefsFromJson.py --json HEFT/Run2/ACoefs.json --mhh 410.22027 --cos_star 0.3870877 --pthh 40.1 --poly chhh_ctth_ctthh_cggh_cgghh_NLO --EFT HEFT --coefficients 0 0 1 0 0 --coefficients_ref 1 1 0 0 0"
