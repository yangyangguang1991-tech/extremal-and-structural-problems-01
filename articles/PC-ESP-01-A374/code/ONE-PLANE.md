# Reconstruction with one two-dimensional local space

The generator covers all grids and active-setting counts for local dimension profiles 1112, 11112 and 111112. It uses Python 3.12 with the standard library and a C++17 compiler. Run the commands from the directory containing `local_rays.py` and the `rigid` and `six` directories.

## Rebuild the input

These commands reconstruct the small dictionary from scratch. The first command directs Python to write plain ASCII even when the shell uses a different default encoding. The scripts check the grid actions and plane dictionary before enumeration.

    python -B -c "import runpy,sys; sys.stdout=open('grids.txt','w',encoding='ascii'); runpy.run_path('three.py',run_name='__main__')"
    python -B rigid/make_rigid.py
    python -B six/make_six.py grids.txt rigid/rigid.txt six/planes.txt

## Count or generate

Use a fresh output filename. Omit the last argument to the executable to compute only the counts and arity histograms. Compare the standard output with [the expected counts](six/counts.txt).

    c++ -std=c++17 -O2 six/six.cpp -o six-run
    ./six-run six/planes.txt six-classes.bin
    python -B six/decode_six.py six/planes.txt six-classes.bin 0

On Windows, compile in a Visual Studio developer shell with `cl /nologo /O2 /EHsc /std:c++17 six/six.cpp /Fe:six-run.exe`. Call the executable with its .exe suffix and the same arguments.

The full optional stream is 583,634,208 bytes in 72,954,276 records. Its SHA-256 is `e98f6708474df3f5a0f134413769938e4eeb7ed1dd0ea240ff91d7176d3228a2`. The generator produces records in a fixed order. The last argument of the decoder is the zero-based record number. Random access requires no traversal of the preceding records.

## Additional sample verification

    python -B six/check_six.py six/planes.txt six-classes.bin

The checker verifies the digest of the entire stream. It then checks the first, middle and last records of each nonempty block indexed by plane number and setting count, omitting repeated indices. On these 144 records it directly evaluates all 763,296 deterministic words, finds 41,865 tight words and tests the tight rank for each class. The rank modulo 1009 reaches one less than the total number of reference coordinates. This lower bound proves the rational rank because each nonzero functional vanishes on all its tight rows. These direct tests sample the stream. Exhaustion follows from the enumeration in the paper.

## Reading the files

The input has five grid sections. A header lists the grid mask, quotient dimension, cycle count, group order, rigid line and family counts, and number of plane representatives. The next line lists the free cells of the spanning-tree gauge in row-major order. Each cycle row contains its mask and normal vector. The rigid line and family rows follow the format of `rigid/rigid.txt`. Each group element lists its images of the twelve cells, the rigid lines and the rigid families. Each plane row gives two basis vectors, its stabilizer order and the indices of the stabilizer elements.

Each eight-byte record encodes the global plane number, the number of settings, up to five rigid family numbers padded on the right with 255, and the index of the plane family. Indices start at zero and rigid families are local to the grid. At each oriented plane height the eligible families are sorted by arity and then by their increasing contact masks. The plane setting occurs last in the decoded arrays. Each mask uses bit 4i+j for the cell (i,j).

The decoder returns a reference vector `constant` and response differences `increments`. Alice's features are the constant 1, first-setting indicators for labels 1 and 2, and second-setting indicators for labels 1, 2 and 3. Bob's answer zero contributes no increment. For each positive answer a, add the vector at index a minus one for that setting. The resulting vector dotted with Alice's features gives the deterministic slack, which must be nonnegative. The fields `words` and `tight` count all deterministic words and those with zero slack.

In the second part of the counts file, `rigid2`, `rigid3` and `rigid4` count rigid settings of the specified arities. The column `plane` gives the arity at the unique plane setting. A value of 1 under `copied` indicates that at least two labels for a single Alice measurement are copies. To obtain an arity histogram without marking the plane setting, sort the entire multiset of arities and add the counts for matching rows.
