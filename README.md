# TCR annotation checker

Flags formatting problems in T-cell receptor records: CDR3 sequences, V and J gene names and HLA
allele names. It checks how a value is written, not whether it is biologically correct or exists in IMGT.
Built with an AI assistant. The sample records are invented.

    python3 check.py sample.csv
    python3 -m unittest
