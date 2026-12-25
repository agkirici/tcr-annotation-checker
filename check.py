"""Format checks for T-cell receptor records: CDR3 sequence, V/J gene names and HLA allele names."""
import csv, re, sys

AMINO = set("ACDEFGHIKLMNPQRSTVWY")
GENE = re.compile(r"TR(AV|AJ|BV|BJ)\d+(-\d+)?(/DV\d+)?(\*\d{2})?")
HLA = re.compile(r"HLA-(A|B|C|DRA|DRB[1345]|DQA1|DQB1|DPA1|DPB1)\*\d{2,3}:\d{2,3}(:\d{2,3}){0,2}[NLSCAQ]?")


def check_record(record):
    problems = []
    cdr3 = record.get("cdr3", "").strip()
    if not cdr3:
        problems.append("cdr3 is missing")
    elif set(cdr3) - AMINO:
        problems.append("cdr3 has characters that are not amino acids")
    elif not (cdr3.startswith("C") and cdr3.endswith(("F", "W"))):
        problems.append("cdr3 should start with C and end with F or W")
    for field, letter in (("v_gene", "V"), ("j_gene", "J")):
        name = record.get(field, "").strip()
        if name and name != "Not reported" and not (GENE.fullmatch(name) and name[3] == letter):
            problems.append(f"{field} is not an IMGT-style {letter} gene name")
    hla = record.get("hla", "").strip()
    if hla and hla != "Not reported" and not HLA.fullmatch(hla):
        problems.append("hla is not written like HLA-A*02:01")
    return problems


def main(path):
    with open(path, newline="") as f:
        results = [(line, check_record(r)) for line, r in enumerate(csv.DictReader(f), start=2)]
    bad = [(line, p) for line, p in results if p]
    for line, problems in bad:
        print(f"line {line}: {'; '.join(problems)}")
    print(f"{len(results)} records checked, {len(bad)} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
