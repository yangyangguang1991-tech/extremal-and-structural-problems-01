"""Independent verification. The compiler and library assumptions are in the appendix."""
from words import evaluate_all
from normal import normal
from tangents import tests
if __name__=='__main__':
 A,P,O,parts,keys=evaluate_all()
 tests(parts,keys,O)
 normal(A,P,O)
 print('PASS: independent root, signs, classical geometry, rank and support tests.')