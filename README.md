# CMOS Circuit Design

Python scripts for generating inverter and NAND circuits and plotting simulation waveforms.

## Getting started

Use a virtual environment and install dependencies with `python -m pip install -r requirements.txt`.

Start with `generate_circuit.py` and `nand_generator.py`. Inspect the simulator paths before running them. The plotting scripts need local waveform files.

## Known issue

The Streamlit interface is incomplete. The logic module imports its own `process_command` function during initialization, blocking app startup.
