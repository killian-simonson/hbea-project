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

Use `--bits 4`, `--bits 6`, or `--bits 8` to choose the Grover search size. Add `--quiet` to reduce intermediate output.

Save the complete output to a text report:

```bash
python3 main.py --grover --bits 4 > test-report.txt
```

## TODOs: "Deliverable	Minimum required content" (mostly copied from project description)
1. **Source code (DONE, main.py):** Complete, runnable source code for key processing, message processing, encryption, decryption, functional tests, Grover experiment, and analysis scripts.
2. **Functional test report (DONE, test-report.txt):**	All common test cases, intermediate values, ciphertexts, recovered plaintexts, PASS/FAIL summary, and execution instructions.
3. **AES comparison (DONE, document):** A structured comparison table with citations and explicit “not specified” entries where appropriate.
4. **Grover experiment (DONE, document + test-report.txt):** Circuit diagram, code, simulator output, measurement results, iteration count, resource assumptions, and 256-bit analytical estimates.
5. ***NIST evaluation (to be done in document):***	Completed checklist with references, evidence, status, explanation, and proposed improvements.
6. ***Vulnerability report (to be done in document):*** At least three vulnerabilities or design limitations, their impact, and proposed mitigations.
7. ***Technical report (to be done at beginning of document):*** A concise, reproducible report explaining the design, implementation, experiments, results, limitations, and references.
8. ***Presentation:*** 3–5 slides summarizing the HBEA design, functional test results, Grover simulation, NIST evaluation, and main conclusions.
9. ***README:*** More comprehensive README.