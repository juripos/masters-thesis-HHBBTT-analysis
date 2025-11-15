#!/usr/bin/env python3
import os
import numpy as np
import matplotlib.pyplot as plt

# Base directories
base_dir = "./rivet_plots_latex/13TeV/TTTF/singleSamples"
sm_dir = os.path.join(base_dir, "SM")
output_dir = "./rivet_plots_latex/13TeV/TTTF/correlation_diff_plots"
os.makedirs(output_dir, exist_ok=True)

# Path to CSV for variable names
csv_file = "./plotting_outputs/plotting_output_600459.csv"

# Path to default.mplstyle
plotDir = os.path.split(os.path.realpath(__file__))[0]
mplstyle_path = os.path.join(plotDir, './rivet_plots_latex/13TeV/TTTF/default.mplstyle')
plt.style.use(mplstyle_path)

# Read variable names from CSV
variable_names = []
with open(csv_file, 'r') as file:
    for line in file:
        line = line.strip()
        if line.startswith("variable_name"):
            parts = line.split()
            if len(parts) == 2:
                variable_names.append(parts[1])

ticks = [i + 1 for i in range(len(variable_names))]

# Limits for axes and colormap
xLims = (0.5, len(ticks)+0.5)
yLims = (0.5, len(ticks)+0.5)
zLims = (-0.4, 0.4)

# Find all correlations__data.py files in SM
sm_plot_files = [f for f in os.listdir(sm_dir) if f.startswith("correlations") and f.endswith("__data.py")]

# sample names
sample_names = {
    "602744" : r"EFT $ggHH$ 0.5 ",
    "602745" : r"EFT $ggHH$ 1.0 ",
    "602746" : r"EFT $ggHH$ -0.5",
    "602747" : r"EFT $ttHH$ 0.5 ",
    "602748" : r"EFT $ttHH$ 1.0 ",
    "602749" : r"EFT $ttHH$ -0.5",
    "000044" : r"EFT $ggHH$ 0.5 ",
    "000045" : r"EFT $ggHH$ 1.0 ",
    "000046" : r"EFT $ggHH$ -0.5",
    "000047" : r"EFT $ttHH$ 0.5 ",
    "000048" : r"EFT $ttHH$ 1.0 ",
    "000049" : r"EFT $ttHH$ -0.5",
    }
    
# Other sample directories
sample_dirs = [d for d in os.listdir(base_dir)
               if os.path.isdir(os.path.join(base_dir, d)) and d != "SM"]

def load_XYZ(datafile):
    """Load X, Y, Z arrays from a __data.py file"""
    dataf = {}
    exec(open(datafile).read(), dataf)
    X = np.unique(dataf['xpoints'])
    Y = np.unique(dataf['ypoints'])[::-1]
    Z = np.array(dataf['ref_zvals']).reshape((len(Y), len(X)))
    return X, Y, Z

# Loop over each correlation plot
for plot_file in sm_plot_files:
    plot_name = plot_file.replace("__data.py", "")
    sm_X, sm_Y, sm_Z = load_XYZ(os.path.join(sm_dir, plot_file))

    # Loop over each sample
    for sample in sample_dirs:
        sample_file = os.path.join(base_dir, sample, plot_file)
        if not os.path.exists(sample_file):
            print(f"Warning: {sample_file} not found, skipping.")
            continue

        X, Y, Z = load_XYZ(sample_file)
        diff = Z - sm_Z

        # Adjust canvas size like original
        figW, figH = plt.rcParams['figure.figsize']
        canvasW = 10
        canvasH = 10
        figW *= canvasW/10.
        figH *= canvasH/9.
        fig, ax = plt.subplots(1, 1)  # <- do NOT pass figsize

        # Plot difference
        pcm = ax.pcolormesh(X, Y, diff, cmap="coolwarm", shading="auto",
                            vmin=zLims[0], vmax=zLims[1])
        cbar = fig.colorbar(pcm, orientation='vertical', ax=ax, pad=0.01)
        cbar.set_label(f"{sample_names[sample]}"r" $-$ SM")

        # Set axes limits to enforce square plot
        ax.set_xlim(xLims)
        ax.set_ylim(yLims)

        # Ticks
        ax.set_xticks([], minor=True)
        ax.set_yticks([], minor=True)
        ax.set_xticks(ticks, labels=variable_names, rotation=45, ha='right', rotation_mode='anchor')
        ax.set_yticks(ticks, labels=variable_names[::-1], rotation=0, ha='right', rotation_mode='anchor')
        ax.tick_params(axis='both', which='major', length=4)
        ax.tick_params(axis='both', which='minor', length=0)

        # Adjust margins exactly like original
        plt.subplots_adjust(
            left   = 1.55 * plt.rcParams['figure.subplot.left'],
            right  = 0.985 * plt.rcParams['figure.subplot.right'],
            top    = 1.0 * plt.rcParams['figure.subplot.top'],
            bottom = 2.2 * plt.rcParams['figure.subplot.bottom'])

        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.set_title("")  # remove subplot title

        # Save each difference as its own file
        out_pdf = os.path.join(output_dir, f"{plot_name}_{sample}_diff.pdf")
        plt.savefig(out_pdf, format='PDF')
        plt.close(fig)
