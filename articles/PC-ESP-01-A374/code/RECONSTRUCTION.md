# Reconstructing the rigid catalogues

Use Python 3.12 and a C++17 compiler. Run these commands from the directory containing the `seven` and `rigid` directories, with `local_rays.py` in that directory. Python uses only the standard library. The dictionary builders reproduce the supplied small dictionary files. The class streams are generated locally and can be omitted by leaving off the last argument to each executable. Use fresh output filenames.

## Seven active settings

    python -B seven/make_dictionary.py
    c++ -std=c++17 -O2 seven/seven.cpp -o seven-run
    ./seven-run seven/dictionary.txt seven-classes.bin
    python -B seven/decode.py seven/dictionary.txt seven-classes.bin 0

The class count and histogram should match [the expected output](seven/counts.txt). The stream has 25,330,809 seven-byte records. Its SHA-256 is `d96417712607e894bf2bdec39ac03a27dcda042b2df2108ec225e8adbe49c860`. This ordering is defined by the generator. Each signed dictionary row uses the six free cells in row-major order off row zero and column zero. In each dictionary row the six height entries are followed by the arity and masks for the positive direction, then the arity and masks for the negative direction. The last 144 lines give signed one-based images of the positive projective representatives under the relabeling group.

## Three through six active settings

    python -B rigid/make_rigid.py
    c++ -std=c++17 -O2 rigid/rigid.cpp -o rigid-run
    ./rigid-run rigid/rigid.txt rigid-classes.txt
    python -B rigid/decode_rigid.py rigid/rigid.txt rigid-classes.txt 505979

The class counts and histograms should match [the expected output](rigid/counts.txt). The stream has 506,485 lines. Its SHA-256 with LF line endings is `2d50a0df5437f084d7bce7b60b3f86b644e58876a1576742cbbbb14a0d58f366`. The first line of the dictionary gives the number of grids. A grid header lists the tight-grid mask, hole count, number of projective lines, number of local families and stabilizer order. It precedes the primitive line vectors, family records and group actions. A family gives the zero-based line index, sign bit, arity, Alice copy flags, ordered contact masks and the unscaled minima at the holes. Each group action maps the line indices and then the family indices, both starting at zero.

## Reading the coefficients

The last argument to a decoder is the zero-based record number. In a decoded record, `constant` and all vectors in `increments` use the Alice features 1, first-setting indicators for labels 1 and 2, then second-setting indicators for labels 1, 2 and 3. Bob answer zero contributes no increment. At setting y, answer a greater than zero adds the vector at index a minus one in that setting's list. Take the dot product of the resulting vector with Alice's features to evaluate a deterministic slack. Each contact mask uses bit 4i+j for the cell (i,j).

On Windows, in a Visual Studio developer shell, compile using `cl /nologo /O2 /EHsc /std:c++17 seven/seven.cpp /Fe:seven-run.exe` and `cl /nologo /O2 /EHsc /std:c++17 rigid/rigid.cpp /Fe:rigid-run.exe`. Call the resulting executables with their .exe suffixes and the same arguments.
