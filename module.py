# call afun() here only
import A
from A.a import afun       # only imports the function
from A.B import b          # imports b.py

afun()     # call function from a.py
b.bfun()   # call function from b.py
