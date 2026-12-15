<h1 align="center">Filter Epoched MEG/EEG Data</h1>

<p align="center">
  Band-pass filters epoched MEG/EEG data with MNE-Python Epochs.filter (FIR or IIR) and reports the filter response and the spectra before and after filtering.
</p>

<p align="center">
  <a href="https://github.com/brainlife/abcd-spec"><img src="https://img.shields.io/badge/ABCD_Spec-v1.1-green.svg" alt="ABCD Spec v1.1"></a>
  <a href="https://doi.org/10.25663/brainlife.app.758"><img src="https://img.shields.io/badge/Brainlife-brainlife.app.758-blue.svg" alt="Run on brainlife.io"></a>
  <a href="license.txt"><img src="https://img.shields.io/badge/License-AGPL--3.0-lightgrey.svg" alt="License"></a>
</p>

## At a glance

<!-- brainlife-app:begin (generated from the App manifest; edit the manifest, not this block) -->

> **Band-pass filters epoched MEG/EEG data with MNE-Python Epochs.filter (FIR or IIR) and reports the filter response and the spectra before and after filtering.**

Applies `mne.Epochs.filter` with the given cut-offs and filter-design options to the selected channels (`picks`) and saves the filtered epochs. It also plots the frequency response of the band-pass filter (`mne.filter.create_filter` and `mne.viz.plot_filter`) and builds an HTML report comparing the original and the filtered epochs with their power spectral densities; `product.json` shows the response plot. An optional notch step (`notch`) runs before the band-pass on the same channels and removes line noise with `mne.filter.notch_filter`. Use it on epochs `.fif` data; filtering continuous data first is usually preferable, because filtering short epochs can introduce edge artefacts.

| | |
|---|---|
| **Inputs** | `neuro/meeg/mne/epochs` |
| **Outputs** | `neuro/meeg/mne/epochs` · `report/html` |
| **Container** | `brainlifemeeg/mne:1.12.1` |
| **Resources** | 4 CPUs · 20 GB memory · 2 h walltime |
| **Run it** | [doi.org/10.25663/brainlife.app.758](https://doi.org/10.25663/brainlife.app.758) |

#### Inputs

| Input | Datatype | Required | Description |
|---|---|---|---|
| `epo` | `neuro/meeg/mne/epochs` | yes | Epoched MEG/EEG data to filter (epochs `.fif`). |

#### Outputs

| Output | Datatype | Description |
|---|---|---|
| `out_dir` | `neuro/meeg/mne/epochs` (tag `filt-epo`) | Filtered epochs (`meg-epo.fif`). |
| `out_figs` | — | Frequency-response plot of the band-pass filter (`filter_response.png`); not archived, shown in `product.json`. |
| `out_report` | `report/html` | HTML report comparing original and filtered epochs, with their power spectral densities (`report.html`). |

<details>
<summary><b>Parameters</b> (14)</summary>

| Parameter | Type | Default | Description |
|---|---|---|---|
| `l_freq` | number | `required` | Lower pass-band edge (Hz). The key must be present; blank becomes `None` (no lower edge, so the data are only low-passed), which MNE accepts. |
| `h_freq` | number | `required` | Upper pass-band edge (Hz). The key must be present; blank becomes `None` (no upper edge, so the data are only high-passed), which MNE accepts. |
| `picks` | string | `required` | Channels to filter, passed to MNE as given: a channel type (e.g. `eeg`), a channel name, `all` or `data`. The key must be present; blank becomes `None`, which MNE accepts and which picks all data channels. A comma-separated list is not parsed and is rejected by MNE. |
| `notch` | string | `required` | Frequencies (Hz) for a separate notch filter, run before the band-pass on the channels selected by `picks`, e.g. `50, 100`. Decimals are allowed; separate items with commas, semicolons or spaces (empty items are ignored). The key must be present; blank becomes `None` and skips the step. Frequencies at or above the Nyquist frequency are skipped with a warning; a non-numeric or non-positive value stops the App with an error in `product.json`. See Technical Details. |
| `filter_length` | string | `required` | FIR filter length: `auto` (chosen from the transition bandwidths) or a duration such as `10s` or `5500ms`. A blank value is rejected by MNE. |
| `l_trans_bandwidth` | string | `required` | Transition bandwidth at the low cut-off: `auto` (chosen from `l_freq`). Only used when `method` is `fir`. A blank value is rejected by MNE. |
| `h_trans_bandwidth` | string | `required` | Transition bandwidth at the high cut-off: `auto` (chosen from `h_freq`). Only used when `method` is `fir`. A blank value is rejected by MNE. |
| `method` | string | `required` | Filter implementation: `fir` (overlap-add FIR) or `iir` (forward-backward IIR via `filtfilt`). |
| `iir_params` | string | `required` | Parameters for IIR filtering, only used when `method` is `iir`. The key must be present; blank becomes `None`, which MNE accepts and which uses its default 4th-order Butterworth (see `mne.filter.construct_iir_filter()`). Passed to MNE as given, and MNE requires a dict, so leave it blank. |
| `phase` | string | `required` | FIR filter phase, only used when `method` is `fir`: `zero` (zero-phase, non-causal), `zero-double` (applied forward and backward, non-causal) or `minimum` (minimum-phase, causal). |
| `fir_window` | string | `required` | Window for the FIR design: `hamming`, `hann` or `blackman`. |
| `fir_design` | string | `required` | FIR design algorithm: `firwin` (`scipy.signal.firwin()`) or `firwin2` (`scipy.signal.firwin2()`). |
| `skip_by_annotation` | string | `required` | Passed to `Epochs.filter` as given. The key must be present; blank becomes `None`, which MNE accepts. MNE only uses it for continuous data, so it has no effect on epochs. |
| `pad` | string | `required` | Padding mode for FIR filtering: any `numpy.pad()` mode, or `reflect_limited`. The key must be present; blank becomes `None`, which MNE accepts. |

</details>

<!-- brainlife-app:end -->

## Running the App

### On brainlife.io

1. Open the App at [doi.org/10.25663/brainlife.app.758](https://doi.org/10.25663/brainlife.app.758).
2. Select the input `epo`: a `neuro/meeg/mne/epochs` dataset from your project.
3. Set the pass-band edges `l_freq` and `h_freq` and the filter-design options, and optionally the line-noise frequencies in `notch` (e.g. `50, 100`).
4. Press **Execute**.
5. The filtered epochs (`meg-epo.fif`) and the HTML report (`report.html`) are saved to your project; the filter-response figure is shown on the process page.

### Locally

You need Singularity/Apptainer, which pulls the image `brainlifemeeg/mne:1.12.1` named in `main`.

1. Clone the App with its `brainlife_utils` submodule:

   ```bash
   git clone --recurse-submodules --branch v1.0 https://github.com/BrainlifeMEEG/filter-epo.git
   cd filter-epo
   ```

2. Create a `config.json` with the input path and the parameters:

   ```bash
   cat > config.json <<'EOF'
   {
       "epo": "/path/to/sub-01_task-example_epo.fif",
       "l_freq": 1,
       "h_freq": 50,
       "picks": "",
       "notch": "",
       "filter_length": "auto",
       "l_trans_bandwidth": "auto",
       "h_trans_bandwidth": "auto",
       "method": "fir",
       "iir_params": "",
       "phase": "zero",
       "fir_window": "hamming",
       "fir_design": "firwin",
       "skip_by_annotation": "",
       "pad": "reflect_limited"
   }
   EOF
   ```

3. Run the App:

   ```bash
   ./main
   ```

   The results are written to `out_dir/`, `out_figs/` and `out_report/`, and `product.json` is written to the current directory.

## Configuration Parameters

The input path is the config key `epo` (an epochs `.fif` file); the other keys are the filter parameters below. The App reads every key directly, so each one must be present in `config.json`, and `load_config()` converts blank strings to `None` before use. A blank value works for `l_freq`, `h_freq`, `picks`, `notch`, `iir_params`, `skip_by_annotation` and `pad`; for `filter_length`, `l_trans_bandwidth`, `h_trans_bandwidth`, `method`, `phase`, `fir_window` and `fir_design` MNE rejects `None`, so a value must be given (shown as `required`).

| key | type | default | description |
|---|---|---|---|
| `l_freq` | number | `required` | Lower pass-band edge (Hz). The key must be present; blank becomes `None` (no lower edge, so the data are only low-passed), which MNE accepts. |
| `h_freq` | number | `required` | Upper pass-band edge (Hz). The key must be present; blank becomes `None` (no upper edge, so the data are only high-passed), which MNE accepts. |
| `picks` | string | `required` | Channels to filter, passed to MNE as given: a channel type (e.g. `eeg`), a channel name, `all` or `data`. The key must be present; blank becomes `None`, which MNE accepts and which picks all data channels. A comma-separated list is not parsed and is rejected by MNE. |
| `notch` | string | `required` | Frequencies (Hz) for a separate notch filter, run before the band-pass on the channels selected by `picks`, e.g. `50, 100`. Decimals are allowed; separate items with commas, semicolons or spaces (empty items are ignored). The key must be present; blank becomes `None` and skips the step. Frequencies at or above the Nyquist frequency are skipped with a warning; a non-numeric or non-positive value stops the App with an error in `product.json`. See Technical Details. |
| `filter_length` | string | `required` | FIR filter length: `auto` (chosen from the transition bandwidths) or a duration such as `10s` or `5500ms`. A blank value is rejected by MNE. |
| `l_trans_bandwidth` | string | `required` | Transition bandwidth at the low cut-off: `auto` (chosen from `l_freq`). Only used when `method` is `fir`. A numeric string such as `"0.5"` is rejected by MNE; a blank value is too. |
| `h_trans_bandwidth` | string | `required` | Transition bandwidth at the high cut-off: `auto` (chosen from `h_freq`). Only used when `method` is `fir`. A numeric string such as `"3"` is rejected by MNE; a blank value is too. |
| `method` | string | `required` | Filter implementation: `fir` (overlap-add FIR) or `iir` (forward-backward IIR via `filtfilt`). |
| `iir_params` | string | `required` | Parameters for IIR filtering, only used when `method` is `iir`. The key must be present; blank becomes `None`, which MNE accepts and which uses its default 4th-order Butterworth (see `mne.filter.construct_iir_filter()`). Passed to MNE as given, and MNE requires a dict, so leave it blank. |
| `phase` | string | `required` | FIR filter phase, only used when `method` is `fir`: `zero` (zero-phase, non-causal), `zero-double` (applied forward and backward, non-causal) or `minimum` (minimum-phase, causal). |
| `fir_window` | string | `required` | Window for the FIR design: `hamming`, `hann` or `blackman`. |
| `fir_design` | string | `required` | FIR design algorithm: `firwin` (`scipy.signal.firwin()`) or `firwin2` (`scipy.signal.firwin2()`). |
| `skip_by_annotation` | string | `required` | Passed to `Epochs.filter` as given. The key must be present; blank becomes `None`, which MNE accepts. MNE only uses it for continuous data, so it has no effect on epochs. |
| `pad` | string | `required` | Padding mode for FIR filtering: any `numpy.pad()` mode, or `reflect_limited`. The key must be present; blank becomes `None`, which MNE accepts. |

## Technical Details

### Filter Implementation

- **FIR filters**: use overlap-add FFT-based filtering for efficiency. Zero-phase filtering is applied by default, which requires extra memory and computation but provides symmetric spectral characteristics.
- **IIR filters**: use forward-backward filtering (`filtfilt`) to achieve a zero-phase response. Risk of filter instability with extreme parameters.

The filter response plot is computed with `mne.filter.create_filter()` from the band-pass settings and shown with `mne.viz.plot_filter()`; it does not include the notch step.

### Notch Filtering

When `notch` is set, the script applies a separate notch filter before the band-pass. `mne.Epochs` has no `notch_filter` method, so the App runs `mne.filter.notch_filter` (zero-phase FIR, Hamming window, stop band of `freq / 200` Hz and 1 Hz transition bands) on the epochs data through `Epochs.apply_function`. Only the channels selected by `picks` are filtered (blank selects all data channels, as in `Epochs.filter`); the other channels are left unchanged. The frequencies are parsed as decimal numbers from items separated by commas, semicolons or spaces, so `50.5` is one frequency and a trailing separator is harmless.

MNE's default notch design is a 6.6 s long FIR filter, which does not fit in typical epochs and would then barely attenuate the line. When the epochs are shorter than 6.6 s, the App therefore designs a shorter filter that fits in an epoch: the stop band and each transition band are `3.6 / T` Hz wide, where `T` is the epoch duration in seconds (3.6 Hz for 1 s epochs). The notch is then wider, so it also attenuates frequencies close to the requested ones, and a warning with the widths used is written to `product.json`. Frequencies at or above the Nyquist frequency are skipped with a warning. If the epochs are too short for the requested frequencies (for example 0.1 s epochs with a 50 Hz notch), the App writes an error to `product.json` and exits.

### Report Generation

Uses the MNE-Python `Report` class to create an interactive HTML report (`out_report/report.html`) with:

- the filter frequency response;
- the original epochs summary and power spectral density;
- the filtered epochs summary and power spectral density.

`product.json` records the filter band and shows the filter-response figure.

## Limitations

- On epochs shorter than 6.6 s the notch is wider than MNE's default (a stop band of `3.6 / T` Hz, see Technical Details) and also attenuates nearby frequencies; its frequency resolution cannot be better than the epoch length allows. Notch the continuous data instead if you need a narrow notch.
- Filtering short epochs can introduce edge artefacts; filtering continuous data first is usually preferable.
- Several parameters must not be left blank (see `Configuration Parameters`); a blank value makes MNE raise a `TypeError`.

## Citing

If you use this App, please cite it, the software it builds on and brainlife.io:

- Filter Epoched MEG/EEG Data. brainlife.io App. [doi:10.25663/brainlife.app.758](https://doi.org/10.25663/brainlife.app.758)
- Gramfort A, et al. MEG and EEG data analysis with MNE-Python. Front Neurosci 7(267):1-13 (2013). [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
- Hayashi S, Caron BA, Heinsfeld AS, et al. brainlife.io: a decentralized and open-source cloud platform to support neuroscience research. *Nature Methods* 21:809–813 (2024). [doi:10.1038/s41592-024-02237-2](https://doi.org/10.1038/s41592-024-02237-2)
- Avesani P, McPherson B, Hayashi S, et al. The open diffusion data derivatives, brain data upcycling via integrated publishing of derivatives and reproducible open cloud services. *Scientific Data* 6:69 (2019). [doi:10.1038/s41597-019-0073-y](https://doi.org/10.1038/s41597-019-0073-y)

## Authors

- Maximilien Chaumon (https://github.com/dnacombo)

## Funding

[![Wellcome-226486/Z/22/Z](https://img.shields.io/badge/Wellcome-226486%2FZ%2F22%2FZ-purple.svg)](https://wellcome.org/)
[![NIH-NINDS-U24NS140384](https://img.shields.io/badge/NIH_NINDS-U24NS140384-green.svg)](https://reporter.nih.gov/project-details/11261037)
[![NIH-NINDS-UM1NS132207](https://img.shields.io/badge/NIH_NINDS-UM1NS132207-green.svg)](https://reporter.nih.gov/project-details/11411328)
[![NIH-NIBIB-R01EB029272](https://img.shields.io/badge/NIH_NIBIB-R01EB029272-green.svg)](https://reporter.nih.gov/project-details/10262925)
[![NIH-NIBIB-R01EB030896](https://img.shields.io/badge/NIH_NIBIB-R01EB030896-green.svg)](https://reporter.nih.gov/project-details/10428625)
[![NIH-NIMH-R01MH126699](https://img.shields.io/badge/NIH_NIMH-R01MH126699-green.svg)](https://reporter.nih.gov/project-details/10460628)
[![NIH-NIDCD-R01DC020088](https://img.shields.io/badge/NIH_NIDCD-R01DC020088-green.svg)](https://reporter.nih.gov/project-details/11140284)
[![NSF-BCS-1734853](https://img.shields.io/badge/NSF_BCS-1734853-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1734853)
[![NSF-BCS-2203524](https://img.shields.io/badge/NSF_BCS-2203524-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2203524)
[![NSF-IIS-1636893](https://img.shields.io/badge/NSF_IIS-1636893-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1636893)
[![NSF-OAC-2148729](https://img.shields.io/badge/NSF_OAC-2148729-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2148729)
[![NSF-IIS-1912270](https://img.shields.io/badge/NSF_IIS-1912270-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1912270)
[![NSF-IIS-2148700](https://img.shields.io/badge/NSF_IIS-2148700-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=2148700)
[![NSF-OAC-1916518](https://img.shields.io/badge/NSF_OAC-1916518-blue.svg)](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1916518)
[![ANR-20-NEUC-0004](https://img.shields.io/badge/ANR-20--NEUC--0004-orange.svg)](https://anr.fr/Project-ANR-20-NEUC-0004/)

<sub>brainlife.io, which runs this App, is publicly funded by Wellcome, the U.S. National Institutes of Health and the U.S. National Science Foundation; acknowledging that support helps keep it running. These Apps were also supported by the French Agence Nationale de la Recherche (ANR-20-NEUC-0004).</sub>

## License

Copyright (c) 2026 MEEG Brainlife team. Licensed under AGPL-3.0, see [license.txt](license.txt).
