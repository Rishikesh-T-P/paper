#!/usr/bin/env bash
# Build both résumé variants and run the ATS checks.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out build
build() {  # $1 = output name, $2 = TeX prefix
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build \
    -jobname="$1" "$2\input{resume.tex}" > "build/$1.log.txt" || { tail -30 "build/$1.log.txt"; exit 1; }
  cp "build/$1.pdf" "out/$1.pdf"
}
build Rishikesh_TP_Resume_NetworkingSDE ""
build Rishikesh_TP_Resume_MLEngineer '\def\MLVARIANT{}'
build Rishikesh_TP_Resume_SoftwareEngineer '\def\GENVARIANT{}'
python3 ats_check.py out/Rishikesh_TP_Resume_NetworkingSDE.pdf --keywords keywords/networking_sde.txt
python3 ats_check.py out/Rishikesh_TP_Resume_MLEngineer.pdf --keywords keywords/ml_engineer.txt
python3 ats_check.py out/Rishikesh_TP_Resume_SoftwareEngineer.pdf --keywords keywords/networking_sde.txt
