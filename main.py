"""
Filter epoched MEG/EEG data.

This app loads epoched data, applies a bandpass (and optional notch)
filter to it using the parameters specified in config.json, saves the
filtered data, and generates a QC report comparing original and
filtered data.

Inputs:
    - epo: Path to epoched MNE data (.fif)
    - l_freq, h_freq: Bandpass filter bounds
    - notch: Optional comma-separated notch filter frequencies (Hz, decimals allowed)
    - filter_length, l_trans_bandwidth, h_trans_bandwidth, method,
      iir_params, phase, fir_window, fir_design, skip_by_annotation, pad,
      picks: Parameters forwarded to mne.Epochs.filter

Outputs:
    - out_dir/epo.fif: Filtered epoched data
    - out_figs/filter_response.png: Filter frequency response plot
    - out_report/report.html: QC report comparing original and filtered data
    - product.json: Metadata about the filtering
"""

# Copyright (c) 2026 brainlife.io
#
# Author: Franco Pestilli

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'brainlife_utils'))

# Standard imports
import mne
import matplotlib.pyplot as plt
from mne.viz import plot_filter, plot_ideal_filter
import re
import math
import numpy as np

# Import shared utilities
from brainlife_utils import (
    load_config,
    setup_matplotlib_backend,
    ensure_output_dirs,
    create_product_json,
    add_info_to_product,
    add_image_to_product,
    exit_with_error,
    warnings_to_product,
    require_config_keys
)

# Set up matplotlib for headless execution
setup_matplotlib_backend()

# Ensure output directories exist
ensure_output_dirs('out_dir', 'out_figs', 'out_report')

# Load configuration
config = load_config()
require_config_keys(config, ['epo'])

# == LOAD DATA ==
fname = config['epo']
epo = mne.read_epochs(fname, preload=True)
epo_orig = epo.copy()
sfreq = epo.info['sfreq']
f = mne.filter.create_filter(epo_orig.get_data(),
                             sfreq,
                             l_freq=config['l_freq'],
                             h_freq=config['h_freq'],
                             filter_length=config['filter_length'],
                             l_trans_bandwidth=config['l_trans_bandwidth'],
                             h_trans_bandwidth=config['h_trans_bandwidth'],
                             method=config['method'],
                             iir_params=config['iir_params'],
                             phase=config['phase'],
                             fir_window=config['fir_window'],
                             fir_design=config['fir_design'])

plt.figure()
fig = plot_filter(f, sfreq, show=False)
fig_path = os.path.join('out_figs', 'filter_response.png')
plt.savefig(fig_path)

product_items = []

# == NOTCH FILTER (optional) ==
# mne.Epochs has no notch_filter method, so apply mne.filter.notch_filter to
# the epochs data (restricted to `picks`, other channels are left untouched).
notch_freqs = []
if config['notch']:
    try:
        # Frequencies in Hz, separated by commas, semicolons or spaces; empty items are ignored
        notch_freqs = sorted({float(x) for x in re.split(r"[,;\s]+", str(config['notch'])) if x})
        if not all(math.isfinite(fr) and fr > 0 for fr in notch_freqs):
            raise ValueError("notch frequencies must be positive numbers")
    except ValueError as err:
        exit_with_error(product_items, f"Invalid 'notch' parameter {config['notch']!r}: {err}")
    above_nyquist = [fr for fr in notch_freqs if fr >= sfreq / 2]
    if above_nyquist:
        notch_freqs = [fr for fr in notch_freqs if fr < sfreq / 2]
        add_info_to_product(product_items,
                            f"Notch frequencies {above_nyquist} Hz are not below the Nyquist frequency "
                            f"({sfreq / 2:g} Hz) and were skipped", 'warning')

if notch_freqs:
    notch_kwargs = {}
    n_times = len(epo.times)
    if 6.6 * sfreq > n_times:
        # MNE's default notch design (1 Hz transition band, Hamming window) is a FIR filter of
        # 6.6 s, longer than the epochs, which makes it largely ineffective. Fall back to a
        # shorter filter that fits in an epoch, with a stop band as wide as its transition bands.
        half_trans = 3.6 * sfreq / n_times
        notch_kwargs = dict(trans_bandwidth=2 * half_trans, notch_widths=half_trans)
        add_info_to_product(product_items,
                            f"Epochs ({n_times / sfreq:.3g} s) are shorter than MNE's default notch filter (6.6 s): "
                            f"used a shorter notch filter with a {half_trans:.3g} Hz wide stop band "
                            f"and {half_trans:.3g} Hz transition bands", 'warning')
    try:
        # Channel indices selected by `picks` (None means all data channels, as in Epochs.filter)
        picked = mne.io.RawArray(np.zeros((len(epo.ch_names), 1)), epo.info, verbose=False)
        picked = picked.pick('data' if config['picks'] is None else config['picks'])
        notch_idx = [epo.ch_names.index(ch) for ch in picked.ch_names]
        epo.apply_function(lambda data: mne.filter.notch_filter(data, sfreq, notch_freqs,
                                                                picks=notch_idx, **notch_kwargs),
                           channel_wise=False)
    except (ValueError, TypeError) as err:
        exit_with_error(product_items,
                        f"Notch filter failed (the epochs may be too short for these notch frequencies): {err}")
    add_info_to_product(product_items, f"Notch filter applied at {notch_freqs} Hz", 'info')

# MNE's own warnings about this filter (e.g. "filter_length is longer than the
# signal, distortion is likely") are shown on brainlife.io, not only in the .err file.
with warnings_to_product(product_items, prefix='Filter: '):
    epo.filter(picks=config['picks'],
               l_freq=config['l_freq'],
               h_freq=config['h_freq'],
               filter_length=config['filter_length'],
               l_trans_bandwidth=config['l_trans_bandwidth'],
               h_trans_bandwidth=config['h_trans_bandwidth'],
               method=config['method'],
               iir_params=config['iir_params'],
               phase=config['phase'],
               fir_window=config['fir_window'],
               fir_design=config['fir_design'],
               skip_by_annotation=config['skip_by_annotation'],
               pad=config['pad'])

report = mne.Report(title='Filtering report')
report.add_figure(fig, title='Filter')
report.add_epochs(epo_orig, 'Original unfiltered data', psd=True)
report.add_epochs(epo, 'Filtered data', psd=True)
report.save(os.path.join('out_report', 'report.html'), overwrite=True, verbose=False, open_browser=False)

epo.save(os.path.join('out_dir', 'meg-epo.fif'), overwrite=True)

# == CREATE PRODUCT.JSON ==
add_info_to_product(product_items, f'Filtered epochs: {config["l_freq"]}-{config["h_freq"]} Hz', 'success')
add_image_to_product(product_items, 'Filter response', filepath=fig_path)
create_product_json(product_items)
