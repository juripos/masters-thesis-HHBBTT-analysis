#!/usr/bin/env python3

import yoda

list_of_yoda_files = [ 
    "MyOutput_HHBBTT_MCGen_14TeV_000044_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000045_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000046_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000047_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000048_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000049_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000091_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000093_TTTF.yoda.gz",
    "MyOutput_HHBBTT_MCGen_14TeV_000459_TTTF.yoda.gz",
    "MyOutput_HHBBTT_600459_cHHH01d0_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602744_cgghh0p5_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602745_cgghh1p0_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602746_cgghhm0p5_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602747_ctthh0p5_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602748_ctthh1p0_TTTF.yoda.gz",
    "MyOutput_HHBBTT_602749_ctthhm0p5_TTTF.yoda.gz",
    ]

def get_total_xs(filename):
    ao = yoda.read(filename, patterns="/_XSEC")
    hist = ao["/_XSEC"]

    total_xs = hist.val()
    return total_xs


for fname in list_of_yoda_files:
    xs = get_total_xs(fname)
    print(f"{fname}: total xsec = {xs} [pb]")

