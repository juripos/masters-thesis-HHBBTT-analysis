import numpy as np
import importlib.util
import os

def import_data_and_err_dicts(filename : str) -> tuple[dict, dict]:
    """
    filename: format: "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"
    """
    # Remove the .py extension and the path to get the module name
    module_name = os.path.splitext(filename.split("/")[-1])[0]
    # print("check module name:", module_name)
    
    # Load the module
    spec = importlib.util.spec_from_file_location(module_name, filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    # Assuming the data dictionary is named 'data_dict'
    # return module.data_dict
    return module.yvals, module.yerrs

def my_chi2(yvals1 : np.array, yerrs1 : np.array, yvals2 : np.array, yerrs2 : np.array, reduced = True) -> float:
    """
    Based on ROOTs TH1::Chi2Test()
    [https://root.cern.ch/doc/v632/classTH1.html#ab7d63c7c177ccbf879b5dc31f2311b27]
    w1i = yvals1i
    w2i = yvals2i
    s1i = yerrs1i
    s2i = yerrs2i
    """

    # Used for testing
    # Result: the definition of chi2 is sensitive to the normalization of only the data (yvals2 *= 2),
    #         but not to a scaling of data+errors (yvals2 *= 2 & yerrs2 *= 2).
    # yvals2 *= 2
    # yerrs2 *= 2

    # Create mask to ignore bins with both errors = 0
    valid_bins = (yerrs1 > 0) | (yerrs2 > 0)

    # exclude empty overflow bins from chi2 calculation
    # this might not be necessary thouhg, sice from what i have seen,
    # y-errors are 0 for empty bins; I leave it here anyways
    if yvals1[0] == 0 or yvals2[0] == 0:
        valid_bins[0]  = False
    if  yvals1[-1] == 0 or yvals2[-1] == 0:
        valid_bins[-1] = False

    # Apply mask
    vals1 = yvals1[valid_bins]
    vals2 = yvals2[valid_bins]
    errs1 = yerrs1[valid_bins]
    errs2 = yerrs2[valid_bins]

    W1 = np.sum(vals1)
    W2 = np.sum(vals2)

    # Chi2 calculation
    chi2 = np.sum((W1*vals2 - W2*vals1)**2 / (W1**2*errs2**2 + W2**2*errs1**2))

    # Degrees of freedom (number of bins - 1)
    ndof = len(vals1) - 1 
    chi2_red = chi2/ndof if ndof>0 else float("nan")

    # Output
    # print(f"Chi² = {chi2:.2f}")
    # print(f"ndof = {ndof}")
    # print(f"Chi²/ndof = {chi2_red:.2f}")
    return chi2_red if reduced else chi2

# Utility for correcting the weights histogram: ###################################################
def import_xedges_xpoints_xerrs_dict(filename : str) -> tuple[dict, dict, dict]:
    """
    filename: format: "rivet_plots/MY_HHBBTT_ANALYSIS/" + histo_name + "__data.py"
    """
    # Remove the .py extension and the path to get the module name
    module_name = os.path.splitext(filename.split("/")[-1])[0]
    # print("check module name:", module_name)
    
    # Load the module
    spec = importlib.util.spec_from_file_location(module_name, filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    # Assuming the data dictionary is named 'data_dict'
    # return module.data_dict
    return module.xedges, module.xpoints, module.xerrs

def replace_dict_in_text(text__data : str, start_string : str, updated_dict: dict, end_string : str = "}") -> str:
    """
    start_string : should look like so 'some_name = {', because the curly bracket will be replaced
    end_string: should be the closing curly bracket
    """
    start_pos = text__data.find(start_string)
    end_pos = text__data.find(end_string, start_pos)
    if start_pos == -1 or end_pos == -1:
        raise ValueError(f"the location of '{start_string}' in {text__data} was not found.")
    start_pos += len(start_string)

    text__data = (text__data[:start_pos-1] + str(updated_dict) + " " + text__data[end_pos+1:] )
    return text__data

# The following is used together with re.sub and the pattern: r"\b(cgghh|ctthh)(m)?([0-9]+p[0-9]+)(_)?"
def replace_coeff(match):
    coeff = match.group(1)
    sign = -1 if match.group(2) == 'm' else 1
    number = match.group(3).replace('p', '.')
    
    if coeff.startswith("cgghh"):
        subscript = "ggHH"
    elif coeff.startswith("ctthh"):
        subscript = "ttHH~"
    
    if sign*float(number) < 0:
        result = rf"$c_{{{subscript}}}=$~{str(sign*float(number))}"
    else:
        result = rf"$c_{{{subscript}}}=$~~{str(sign*float(number))}"
    
    # If there's a trailing underscore (matched in group 4), replace it with a comma + space
    if match.group(4):
        result += "\"\"\\n\"r\""
    return result
