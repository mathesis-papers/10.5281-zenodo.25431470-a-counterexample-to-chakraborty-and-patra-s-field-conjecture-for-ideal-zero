A counterexample to Chakraborty and Patra's field conjecture for ideal zero products
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or pdflatex note.tex twice.
The bibliography is in the source.

Run python3 check.py to enumerate all 256 subsets of the eight-element ring,
then test each ideal pair and triple. The zero counts are 27 and 203.
Run python3 lattice.py to enumerate ideals as finite sums of principal ideals
in both 128-element algebras. This gives identical sets of 72 ideals and
767 versus 762 zero pairs. The parameter is T^2+T or T in F2[T]/(T^4+T+1).
The polynomial has no binary root and is coprime to T^2+T+1, hence irreducible.
Both programs use Python 3 and its standard library.

The linked Lean declaration result refutes Conjecture 4.2 at length two.
The all-length formulas, reconstruction theorem and lattice example have
written proofs in the note.
