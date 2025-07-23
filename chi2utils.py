import numpy as np
import importlib.util
import os

def import_data_and_err_dicts(filename : str) -> tuple[dict, dict]:
    """
    filename: format: "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"
    val_err_switch: 1: retreive values, 2: retreive errors
    """
    # Remove the .py extension to get the module name
    module_name = os.path.splitext(filename.split("/")[-1])[0]
    print("check module name:", module_name)
    
    # Load the module
    spec = importlib.util.spec_from_file_location(module_name, filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    # Assuming the data dictionary is named 'data_dict'
    # return module.data_dict
    return module.yvals, module.yerrs

def my_chi2(yvals1 : np.array, yerrs1 : np.array, yvals2 : np.array, yerrs2 : np.array) -> float:
    # Mmask to ignore bins with zero error
    valid_bins = (yerrs1 > 0) | (yerrs2 > 0)
    # valid_bins = np.ones_like(yerrs1, dtype=bool)

    # Apply mask
    vals1 = yvals1[valid_bins]
    vals2 = yvals2[valid_bins]
    errs1 = yerrs1[valid_bins]
    errs2 = yerrs2[valid_bins]

    # Combined uncertainty
    combined_errors = np.sqrt(errs1**2 + errs2**2)

    # Chi2 calculation
    chi2 = np.sum((vals1 - vals2)**2 / combined_errors**2)

    # Degrees of freedom (number of bins used)
    ndof = len(vals1)
    chi2_red = chi2 / ndof if ndof > 0 else float("nan")

    # Output
    print(f"Chi² = {chi2:.2f}")
    print(f"ndof = {ndof}")
    print(f"Chi²/ndof = {chi2_red:.2f}")
    return chi2_red