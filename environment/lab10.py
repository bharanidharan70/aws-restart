import re

with open("preproinsulin-seq.txt") as f:
    raw = f.read()

clean = re.sub(r'[^a-z]', '', raw.lower())

print("Sequence length:", len(clean))
print(clean)

with open("preproinsulin-seq-clean.txt", "w") as f:
    f.write(clean)

seq = open("preproinsulin-seq-clean.txt").read().strip()

lsinsulin = seq[0:24]      # 24
binsulin = seq[24:54]      # 30
cinsulin  = seq[54:89]     # 35
ainsulin = seq[89:110]     # 21

open("lsinsulin-seq-clean.txt", "w").write(lsinsulin)
open("binsulin-seq-clean.txt", "w").write(binsulin)
open("cinsulin-seq-clean.txt", "w").write(cinsulin)
open("ainsulin-seq-clean.txt", "w").write(ainsulin)

print(len(lsinsulin), len(binsulin), len(cinsulin), len(ainsulin))
