from dual_chow_lab.examples import uniform_matroid
from dual_chow_lab.dual_chow import dual_chow_polynomial
from dual_chow_lab.analysis import numerical_roots

poset = uniform_matroid(rank=2, n=3)
poly = dual_chow_polynomial(poset)

print("Example:", poset.name)
print("Dual Chow polynomial:", poly)
print("Numerical roots:", numerical_roots(poly)["roots"])
