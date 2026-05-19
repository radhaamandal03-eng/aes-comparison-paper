# AES-128 vs AES-256 for Image Encryption - Research Paper

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This repository contains the complete source code, raw data, and LaTeX source for the paper:

> *AES-128 vs AES-256 for Encrypting Images : Analysis of Quality, Security, and Performance using an Adaptive Selection Model*  
> Anuradha Mandal, Madhuri Khasdev, Mr. Ritesh Pandey Head of Department & Lecturer CSE, Goverment Polytechnic college, Betul, India.

## 📄 Contents

- `main.tex` – Full LaTeX paper (IEEE conference format). All figures generated within LaTeX.
- `data/timing_results.csv` – Raw timing measurements (100 KB to 10 MB images).
- `scripts/benchmark.py` – Python script to reproduce benchmarks.

## 🚀 How to Compile the Paper

1. Install LaTeX (TeX Live, MiKTeX) or use [Overleaf](https://overleaf.com).
2. Upload `main.tex`.
3. Compile with `pdflatex main.tex` (run twice for references).

## 🔁 Reproducing Benchmarks

```bash
cd scripts/
pip install pycryptodome numpy
python benchmark.py
