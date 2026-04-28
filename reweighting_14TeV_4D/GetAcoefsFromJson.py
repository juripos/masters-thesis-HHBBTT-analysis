import json
import argparse
import numpy as np
import os, sys

def GetcTermVec(C_in, polyArg):

    if polyArg == 'cdp_cp_ctp_cpg_ctg_NLO':
        cdp, cp, ctp, cpg, ctg = C_in
        cTermVec = [1 ,cdp, cdp**2, cp ,cp**2, ctp, ctp**2, cpg , cpg**2, cdp*cp, ctp*cp, cpg*cp, cdp*ctp, ctp*cpg, cdp*cpg, cdp*ctg, cp*ctg, ctp*ctg, cpg*ctg, ctg]

    elif polyArg == 'chhh_ctth_ctthh_cggh_cgghh_NLO':
        chhh, ctth, ctthh, cggh, cgghh = C_in
        cTermVec = [(ctth**4), (ctthh**2), ((ctth**2)*(chhh**2)), ((cggh**2)*(chhh**2)), (cgghh**2), (ctthh*ctth**2),
                    
                    ((ctth**3)*(chhh)), ((ctthh)*(ctth)*(chhh)), ((ctthh)*(cggh)*(chhh)), ((ctthh)*(cgghh)),

                    ((ctth**2)*(cggh)*(chhh)), ((ctth**2)*(cgghh)), ((ctth)*(chhh**2)*cggh), ((ctth)*(chhh)*(cgghh)),

                    ((cggh)*(chhh)*(cgghh)), ((ctth**3)*(cggh)), ((ctth)*(ctthh)*(cggh)), ((ctth)*(cggh**2)*(chhh)),

                    ((ctth)*(cggh)*(cgghh)), ((ctth**2)*(cggh**2)), ((ctthh)*(cggh**2)), ((cggh**3)*(chhh)), ((cggh**2)*(cgghh))]

    elif polyArg == 'chhh_ctth_ctthh_cggh_cgghh_NLO_14TeV':
        chhh, ctth, ctthh, cggh, cgghh = C_in
        if cggh != 0: raise ValueError(f'Warning: Tried to use {polyArg} but cggh was not 0.0!')
        # cTermVec = [(ctth**4), (ctthh**2), ((ctth**2)*(chhh**2)), (cgghh**2), (ctthh*ctth**2),
        #             ((ctth**3)*(chhh)), ((ctthh)*(ctth)*(chhh)), ((ctthh)*(cgghh)),
        #             ((ctth**2)*(cgghh)), ((ctth)*(chhh)*(cgghh))]
        cTermVec = [1, cgghh**2, ctthh**2, ctthh*cgghh, ctthh, cgghh]

    else:
        raise ValueError(f'WARNING: The argument for the polynomial ({polyArg}) is not found. Specify a new one.')

    return cTermVec

# Load the JSON data from a file
def load_json(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

# Check if a value lies within a given bin range
def is_in_bin(value, bin_range):
    return bin_range[0] <= value < bin_range[1]

# Find the A_coefficients based on input values
def find_a_coefficients(data, mhh, cos_star, pthh, ht_jets):
    for entry in data:
        if (is_in_bin(mhh, entry['mhh_bin']) and
            is_in_bin(cos_star, entry['CosThetaStar_bin']) and
            is_in_bin(pthh, entry['PtHH_bin']) and
            is_in_bin(ht_jets, entry['HTJets_bin'])):
            return entry['A_coefficients']
    return None  # Return None if no matching bin is found

# Main function to use the script
def main():
    # Argument parser
    parser = argparse.ArgumentParser(description="Find A_coefficients for given mhh, CosThetaStar, PtHH and HTJets values.")
    parser.add_argument("--json", type=str, required=True, help="Path to the JSON file containing data.")
    parser.add_argument("--mhh", type=float, required=True, help="Value of mhh.")
    parser.add_argument("--cos_star", type=float, required=True, help="Value of CosThetaStar.")
    parser.add_argument("--pthh", type=float, required=True, help="Value of PtHH.")
    parser.add_argument("--ht_jets", type=float, required=True, help="Value of HTJets.")
    parser.add_argument ("--poly", default=None, help = 'Specify the polynomial you wish to fit to: cdp_cp_ctp_cpg_ctg_NLO')
    parser.add_argument ("--EFT", default=None, help = 'Specify the polynomial you wish to fit to: cdp_cp_ctp_cpg_ctg_NLO')
    parser.add_argument('-c', '--coefficients',nargs='+' ,  default = 0 ,help = 'coefficients to Reweight to: cHBox, cH, ctH, ctG, cHG.')
    parser.add_argument('-cr', '--coefficients_ref',nargs='+' ,  default = 0 ,help = 'coefficients of ref. sample to Reweight from: cHBox, cH, ctH, ctG, cHG.')
   
    
    # Parse arguments
    args = parser.parse_args()

    # Load the data
    data = load_json(args.json)
    
    # Find and print the corresponding A_coefficients
    a_coefficients = find_a_coefficients(data, args.mhh, args.cos_star, args.pthh, args.ht_jets)
    if a_coefficients is not None:
        print("A_coefficients:", a_coefficients)
    else:
        print("No matching bin found for the given inputs.")

    if args.coefficients is not None:

        if args.EFT == "SMEFT":
            cdp, cp, ctp, cpg, ctg  = float(args.coefficients[0]), float(args.coefficients[1]) , float(args.coefficients[2]), float( args.coefficients[3]), float( args.coefficients[4])
            C_in = cdp, cp, ctp, cpg, ctg
            cdp_r, cp_r, ctp_r, cpg_r, ctg_r  = float(args.coefficients_ref[0]), float(args.coefficients_ref[1]) , float(args.coefficients_ref[2]), float( args.coefficients_ref[3]), float( args.coefficients_ref[4])
            C_inref = cdp_r, cp_r, ctp_r, cpg_r, ctg_r
        elif args.EFT == "HEFT":
            chhh, ctth, ctthh, cggh, cgghh  = float(args.coefficients[0]), float(args.coefficients[1]) , float(args.coefficients[2]), float( args.coefficients[3]), float( args.coefficients[4])
            C_in = chhh, ctth, ctthh, cggh, cgghh
            chhh_r, ctth_r, ctthh_r, cggh_r, cgghh_r  = float(args.coefficients_ref[0]), float(args.coefficients_ref[1]) , float(args.coefficients_ref[2]), float( args.coefficients_ref[3]), float( args.coefficients_ref[4])
            C_inref = chhh_r, ctth_r, ctthh_r, cggh_r, cgghh_r
        
        c_vec = GetcTermVec(C_in, args.poly)
        dsigmaEFT = np.dot(c_vec,a_coefficients)

        c_vecref = GetcTermVec(C_inref, args.poly)
        dsigma_ref = np.dot(c_vecref, a_coefficients)
        EFTweight = dsigmaEFT/dsigma_ref
        print(f"EFT weight = {EFTweight}")

        
if __name__ == "__main__":
    main()
    
