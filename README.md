# HBEA Project

## Running the program

Install the optional Grover dependencies:

```bash
python3 -m pip install qiskit matplotlib
```

Run the functional tests:

```bash
python3 main.py
```

Run the functional tests and Grover experiment:

```bash
python3 main.py --grover --bits 4
```

- `--grover` runs the functional tests first, then the Grover experiment.
- `--bits 4`, `--bits 6`, or `--bits 8` select 16, 64, or 256 search candidates.
- `--quiet` suppresses intermediate output.

Save the complete output to a text report:

```bash
python3 main.py --grover --bits 4 > test-report.txt
```

## Implementation

`main.py` derives keys from SHA-256, encrypts/decrypts 32-byte blocks, and provides Feistel-style HBEA processing and functional tests. The Grover experiment uses Qiskit to search a reduced candidate space.

## TODOs

1. **Source code — Done (`main.py`)**: Key processing, message processing, encryption, decryption, functional tests, Grover experiment, and analysis scripts.
2. **Functional test report — Done (`test-report.txt`)**: Test cases, intermediate values, ciphertexts, recovered plaintexts, PASS/FAIL summary, and execution instructions.
3. **AES comparison — Done (document)**: Structured comparison table with citations and explicit “not specified” entries.
4. **Grover experiment — Done (document + `test-report.txt`)**: Circuit diagram, code, simulator output, measurements, iteration count, resources, and 256-bit estimate.
5. **NIST evaluation — Done (document)**: Checklist with references, evidence, status, explanation, and improvements.
6. **Vulnerability report — Done (document)**: At least three vulnerabilities or limitations, impacts, and mitigations.
7. **Technical report — Done (document)**: Reproducible design, implementation, experiments, results, limitations, and references.
8. **Presentation — Done**: 3–5 slides covering the design, tests, Grover simulation, NIST evaluation, and conclusions.
9. **README — Done**: Comprehensive project documentation.
