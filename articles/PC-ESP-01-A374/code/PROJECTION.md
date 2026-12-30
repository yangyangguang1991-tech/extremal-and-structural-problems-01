## Projected searches on the 3 by 4 grid

These programs use Python 3.10 or later with the standard library and a C++17 compiler. Run the commands from the code directory. Both executables read the same text from standard input. The following commands use POSIX redirection. On Windows use Command Prompt for redirection and `cl /std:c++17 /O2 /EHsc three.cpp`, followed by the corresponding command for `higher.cpp`, in a Visual Studio developer shell.

```sh
python3 -B three.py > grids.txt
c++ -O3 -std=c++17 three.cpp -o three
c++ -O3 -std=c++17 higher.cpp -o higher
./three < grids.txt > triples.txt
python3 -B decode.py triples.txt
python3 -B decode.py triples.txt --record 1
./higher --counts < grids.txt > higher.txt
python3 -B decode.py higher.txt --higher
```

The first search lists 70,239 classes with three settings. The decoder recovers the coefficients of every record, verifies the contact equations, checks the orientation and missing cells, removes physical label dependence for the distinctness test, and compares the cross-tabulation with the supplied census. The option `--record N` selects the one-based line number and also checks the deterministic table directly.

The second search counts the dimension profiles 1113, 1114, 1123 and 11113. In count mode each line contains the number of settings, number of omitted cells, dimension digits, sorted arities, a flag for distinct Alice outputs and the count. The flag is 1 if neither Alice measurement has a repeated output. The command `./higher < grids.txt > higher-keys.txt` instead writes a representative of every class. This can produce hundreds of megabytes. Decode one of them with `python3 -B decode.py higher-keys.txt --record 1`. Both generators report progress on standard error.

A representative line begins with the grid mask and the nondecreasing dimension digits. Each subsequent block contains a setting's arity and one decimal contact mask per output. Bit `4*i+j` corresponds to Alice's outputs `(i,j)`, both counted from zero. The dimension digits need not follow the order of the setting blocks. Decoding returns the local dimensions in block order, the arities, the integer coefficient vector, the omitted cells as bit indices and the number of tight deterministic words.
