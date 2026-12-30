# Two or three local planes on the 3 by 4 grid

The single-threaded C++17 program reads the first two connected grid dictionaries produced by `three.py`. It uses no supplied class counts. It chooses one representative in each permutation orbit and writes the complete arity histogram in CSV format.

Run in a directory containing the program, the comparison script and the generated grid file. Adjust the path of the supplied census to its location.

    c++ -std=c++17 -O3 four.cpp -o four
    ./four < grids.txt > counts.csv
    python -B compare.py counts.csv data/arity-dimension-census.csv

In a Visual Studio developer command prompt, compile with `cl /nologo /O2 /EHsc /std:c++17 four.cpp`, then replace `./four` with `four.exe`. Use cmd.exe for redirection. The comparison checks each arity and Alice-copy category separately.

For optional individual records, supply the dimension profile and a fresh output path.

    ./four 1122 classes.txt < grids.txt > histogram.csv
    python -B decode.py classes.txt --record 1

Allowed selections are 1122, 1222, 11122 and 0 for all profiles. Each line consists of the tight-grid bit mask and the profile followed by each setting's arity and sorted contact masks. Blocks are sorted by arity and then lexicographically. The canonicalization first minimizes the plane list, then the rigid line list, then the sorted contact families. Each record is sufficient to recover the entire Bell score. Generating all records is optional and requires several gigabytes of free storage. The default run does not store the stream.

