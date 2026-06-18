## 13 TeV

At first, run `/home/fr/fr_jp342/setup_rthena4.1.0.sh` to activate the setup

### Usual analysis runs

Running analysis with
```bash
./run_athena.sh $1 $2
```
(do not forget to **compile** the cpp routine firtst)

### Reweghting runs

Extract the reweighting histogram first with `extract_reweghting_factors_*.py`. They are extracted from the current plotted histograms in the `./rivet_plots` folder. They get then stored to the `reweighting_inputs` folder


## 14 TeV

Running usually with the .hepmc files
For running locally:

### Reweighting runs

Create the parameterization with `get_parametrization*.py`. Then 