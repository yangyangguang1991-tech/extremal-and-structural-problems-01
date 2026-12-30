# Height thresholds for point evaluation in Paley-Wiener spaces

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Extremal and Structural Problems, Volume I](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01) · [PC-ESP-01-A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A024)

[Article](thresholds.md) · [PDF](thresholds.pdf) · [TeX](thresholds.tex) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

The theorem gives explicit lower height thresholds for strict comparison with real evaluation on fourteen closed exponent intervals from 1.060 through 1.963. The first page gives the table in the original height variable. A boundary exponent may use the smaller of its two neighboring thresholds. The conclusion leaves smaller heights outside the theorem.

## Reproduce the bounds

Run the following from the extracted folder with 64-bit Python 3.12. The sole extra Python package is [python-flint](https://pypi.org/project/python-flint/0.9.0/), a public interface to FLINT and Arb. It is not redistributed here. After installation, both calculations run offline. No earlier article files or downloaded tables are required.

    python -m pip install -r requirements.txt
    python -B verify.py

The final line should read

    30 real costs, 14 thresholds and 7195 closed rectangles checked

The [driver](verify.py) runs both programs and compares their complete outputs with the included text files after normalizing line endings. It checks the common prices, the continuity of the exponent partition, the heights, and the positive margins. The trial zeros and interval endpoints are literal rational data in the programs.

* [Real-axis integral bounds](phase-costs.py) produce [four columns](phase-costs.txt). They give the right endpoint in thousandths, the target and certified upper bound in billionths, and the difference in billionths.
* [Height estimates](phase-boxes.py) produce [six columns](phase-boxes.txt). They give the two exponent endpoints and starting height in thousandths, the price in billionths, the number of accepted rectangles, and a lower bound for the least surplus in trillionths.

To typeset the article with a current TeX Live distribution, run the following command twice.

    pdflatex -no-shell-escape -halt-on-error thresholds.tex

## Attribution

The article describes the relationship with [the matrix estimate](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/matrix.md) and [the square-root estimate](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/loss.md). It restates the analytic ingredients and includes its own numerical inputs. The real-axis monotonicity theorem is taken from [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=2). The conjecture is due to [Brevig, Chirre, Ortega-Cerdà and Seip](https://arxiv.org/pdf/2210.13922#page=57).

Original prose, mathematics and data are licensed under [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original software is licensed under the [MIT License](LICENSES/MIT.txt). Cite the article by title, author, volume and identifier.
