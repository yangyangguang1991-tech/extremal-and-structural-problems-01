# Reproducing the calculations

Run these commands from the root of the extracted volume or a standalone package. Use Python 3.12 with assertions enabled. The default command checks the files and the local links. It does not execute the research programs.

    python -B verify.py

Select a question, or a single program by name. For example, in the complete volume the following commands run the two supplementary calculations for Questions 007 and 009.

    python -B verify.py --replay PC-ESP-01-007 --program stationary_fixed.py
    python -B verify.py --replay PC-ESP-01-009 --program column-counts.cjs

For Question 061, install the pinned libraries in a fresh Python 3.12 environment before running the grid calculation. See [the computation guide](articles/PC-ESP-01-A373/code/README.md) for memory and arithmetic assumptions.

    python -m pip install -r articles/PC-ESP-01-A373/code/requirements.txt

    python -B verify.py --replay PC-ESP-01-061

Question 062 uses the Python standard library, Node.js and a C++17 compiler. The bibliography is embedded in the paper. See [the enumeration guide](articles/PC-ESP-01-A374/code/README.md) for additional independent searches.

    python -B verify.py --replay PC-ESP-01-062

Run the registered tests with the following command. The runner copies the script and listed inputs into a temporary directory. It compares JSON values where a reference object is given and compares the SHA-256 of LF-normalized output where a digest is given. By default the runner executes each distinct job once.

    python -B verify.py --replay all

To run every registered occurrence in a separate working directory, including repeated programs, use the following command instead.

    python -B verify.py --replay all --each

See [the test specifications](checks.json) for exact arguments and expected values. Use Node.js 24.12.0 for JavaScript and Python 3.11 or 3.12 for Python. Some mathematical supplements have separate commands and dependencies, including python-flint 0.9.0. Consult the paper, the article's code directory and the accompanying source files for these. Optional comparisons against published papers require a lawful copy of the cited work. They are separate from the calculations that establish the results.

To typeset an article, open its directory and run the following command three times. For the collected volume, run the second command twice from the volume directory. Use TeX Live 2026 with pdfLaTeX. The collected volume contains article texts. Entry-specific supplements are supplied separately.

    pdflatex -no-shell-escape -halt-on-error article.tex
    pdflatex -no-shell-escape -halt-on-error -jobname=ESP-01 main.tex

File checks and matching outputs support reproducibility. The scope of each argument is given in its own text.

## Coverage

The register covers only the commands in checks.json. Individual supplements and article appendices can have separate instructions. A question without a registered test still has its files checked by the default command. Commands that specify a question are available only in selections containing that question. Only the complete volume includes the collected PDF and its source directory. The guide generator in the complete volume uses ReportLab 4.4.9.
