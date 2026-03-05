## Overview
The aim of this project is to prove Einstein's theory of special relativity by analyzing data from the Global Muon Detector Network (Nagoya Station, 2025)
and comparing the average muon flux to Special Relativistic predictions and Classical Physical predictions. A linear regression model is used to correct
atmospheric noise in the first half (Jan 1st to July 14th) before data is analyzed.

## File Structure
- `parse_data.py` — parses raw GMDN txt files into clean pandas dataframes
- `ai_model.py` — trains linear regression model, applies atmospheric correction
- `analysis.py` — calculates muon flux, generates graphs, prints key results
-  Uncorrected and Corrected data files from Nagoya station are included as wel

## Data Source
GMDN collaboration, Global Muon Detector Network (GMDN) data, Nagoya Station 2025.
Shinshu University. http://hdl.handle.net/10091/0002001448

## Author
Luis Vargas — Boston School International, Panama (2026)

## Acknowledgements
Data provided by the GMDN collaboration, Shinshu University, Japan.
Special thanks to Professor Chihiro Kato for making this dataset publicly available.
