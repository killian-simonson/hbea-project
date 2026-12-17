from hashlib import sha256

PRINT_DETAILS = True

def print_details(label, data, indent=1):
    if PRINT_DETAILS:
        print(f"{'  ' * indent}{label}: {data.hex().upper()}")


def print_detail_section(label):
    if PRINT_DETAILS:
        print(f"\n[{label}]")


S1 = (
    (14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7),
    (0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8),
    (4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0),
    (15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13),
)

S2 = (
    (15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10),
    (3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5),
    (0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15),
    (13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9),
)

S3 = (
    (10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8),
    (13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1),
    (13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7),
    (1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12),
)

S4 = (
    (7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15),
    (13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9),
    (10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4),
    (3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14),
)

S5 = (
    (2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9),
    (14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6),
    (4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14),
    (11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3),
)

S6 = (
    (12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11),
    (10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8),
    (9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6),
    (4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13),
)

S7 = (
    (4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1),
    (13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6),
    (1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2),
    (6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12),
)

S8 = (
    (13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7),
    (1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2),
    (7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8),
    (2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11),
)

S_BOXES = (S1, S2, S3, S4, S5, S6, S7, S8)

IP = [58, 50, 42, 34, 26, 18, 10, 2,
      60, 52, 44, 36, 28, 20, 12, 4,
      62, 54, 46, 38, 30, 22, 14, 6,
      64, 56, 48, 40, 32, 24, 16, 8,
      57, 49, 41, 33, 25, 17, 9, 1,
      59, 51, 43, 35, 27, 19, 11, 3,
      61, 53, 45, 37, 29, 21, 13, 5,
      63, 55, 47, 39, 31, 23, 15, 7]

IP_INV = [IP.index(position) + 1 for position in range(1, 65)]

PC1 = (
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
)

PC2 = (
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
)

EXPANSION = (
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
)

P_PERMUTATION = (
    16, 7, 20, 21, 29, 12, 28, 17,
    1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9,
    19, 13, 30, 6, 22, 11, 4, 25,
)

# Ensures the input is in bytes.
def ensure_bytes(data):
    if isinstance(data, str):
        return data.encode("utf-8")
    if isinstance(data, bytearray):
        return bytes(data)
    if isinstance(data, bytes):
        return data
    raise TypeError("data must be a string, bytes, or bytearray")

# Decodes hexadecimal text into bytes.
def decode_hex(data, name):
    if not isinstance(data, str):
        raise TypeError(f"{name} must be a hexadecimal string")
    try:
        return bytes.fromhex(data)
    except ValueError as error:
        raise ValueError(f"{name.capitalize()} must be a valid hexadecimal string") from error

# XORs two equal-length byte strings.
def xor_bytes(left, right):
    if len(left) != len(right):
        raise ValueError("Operands must have the same length")

    left_int = int.from_bytes(left, "big")
    right_int = int.from_bytes(right, "big")
    return (left_int ^ right_int).to_bytes(len(left), "big")

# Reorders input bits according to a permutation table.
def permute(data, permutation):
    input_bits = len(data) * 8
    if any(position < 1 or position > input_bits for position in permutation):
        raise ValueError("Permutation positions must be within the input bit length")

    output_bits = len(permutation)
    bits = f"{int.from_bytes(data, 'big'):0{input_bits}b}"
    permuted = "".join(bits[position - 1] for position in permutation)
    return int(permuted or "0", 2).to_bytes((output_bits + 7) // 8, "big")

# Applies the first DES-style key permutation.
def permuted_choice_1(key):
    key = ensure_bytes(key)
    if len(key) != 8:
        raise ValueError("PC1 input must be exactly 8 bytes")
    return permute(key, PC1)

# Applies the second DES-style key permutation.
def permuted_choice_2(key):
    key = ensure_bytes(key)
    if len(key) != 7:
        raise ValueError("PC2 input must be exactly 7 bytes")
    return permute(key, PC2)

# Transforms a Feistel half using expansion, mixing, substitution, and permutation.
def feistel_function(right, key):
    if len(right) != 4 or len(key) != 6:
        raise ValueError("Feistel function expects a 4-byte half and 6-byte key")

    # Expansion
    expanded = permute(right, EXPANSION)
    print_details("Expansion", expanded, 3)

    # XOR with round key
    mixed = xor_bytes(expanded, key)
    print_details("XOR with round key", mixed, 3)
    substituted = 0
    mixed_bits = f"{int.from_bytes(mixed, 'big'):048b}"

    # Substitute each 6-bit group using the corresponding S-box.
    for index, box in enumerate(S_BOXES):
        six_bits = mixed_bits[index * 6:(index + 1) * 6]    # Get the next 6 bits
        row = int(six_bits[0] + six_bits[-1], 2)            # Get the row from the first and last bits
        column = int(six_bits[1:-1], 2)                     # Get the column from the middle 4 bits
        substituted = (substituted << 4) | box[row][column] # Append the 4-bit S-box output (shifting in order to concatenate)

    substituted_bytes = substituted.to_bytes(4, "big")
    print_details("S-box output", substituted_bytes, 3)
    
    # Final permutation
    result = permute(substituted_bytes, P_PERMUTATION)
    print_details("P-permutation output", result, 3)
    return result

# Applies one Feistel round to a pair of halves.
def feistel_round(left, right, key):
    if len(left) != 4 or len(right) != 4:
        raise ValueError("Feistel round expects two 4-byte halves")
    function_output = feistel_function(right, key)
    new_right = xor_bytes(left, function_output)
    result = right + new_right
    return result

# Applies the initial block permutation.
def initial_permute(block):
    return permute(block, IP)

# Applies the inverse initial block permutation.
def reverse_initial_permute(block):
    return permute(block, IP_INV)

# Concatenates two byte strings.
def concat(left, right):
    return left + right

# Splits block data into left and right halves.
def split(data):
    mid = len(data) // 2
    return data[:mid], data[mid:] 

# Derives the round keys from a master key or digest.
def preprocess_key(key, key_is_digest=False):
    key = ensure_bytes(key)
    if key_is_digest:
        if len(key) != 32:
            raise ValueError("Master key digest must be exactly 32 bytes")
        hashed = key
    else:
        hashed = sha256(key).digest()

    # Split the 32-byte hashed key into 8 segments of 4 bytes each
    chunks = [hashed[i:i + 4] for i in range(0, len(hashed), 4)]
    print_details("Master key (test only)", hashed)
    for i, chunk in enumerate(chunks, 1):
        print_details(f"Key segment {i}", chunk)

    # Combine the segments into 4 pairs for round key generation
    combined_keys = [
        concat(chunks[0], chunks[2]),
        concat(chunks[1], chunks[3]),
        concat(chunks[4], chunks[6]),
        concat(chunks[5], chunks[7]),
    ]

    # Generate round keys using the combined segments
    round_keys = []
    for index, combined_key in enumerate(combined_keys, start=1):
        print_details(f"Combined key {index}", combined_key)
        selected_bytes = permuted_choice_1(combined_key)
        print_details("PC-1 output", selected_bytes, 2)
        selected_bits = f"{int.from_bytes(selected_bytes, 'big'):056b}"
        left = selected_bits[:28]
        right = selected_bits[28:]
        left = left[1:] + left[:1]
        right = right[1:] + right[:1]
        shifted = int(left + right, 2).to_bytes(7, "big")
        print_details("Shifted key", shifted, 2)
        round_key = permuted_choice_2(shifted)
        print_details(f"Round key {index}", round_key, indent=2)
        round_keys.append(round_key)

    return round_keys

# Pads block data to an exact multiple of the block size.
def pad_block(data, block_size):
    padding_length = block_size - (len(data) % block_size)
    return data + bytes([padding_length]) * padding_length

# Encrypts one 32-byte block.
def encrypt_block(block, key, key_is_digest=False):
    if len(block) != 32:
        raise ValueError("Block must be exactly 32 bytes")

    # Derive round keys from the master key or digest
    round_keys = preprocess_key(key, key_is_digest)

    # Split the block into 8 segments of 4 bytes each for processing
    chunks = [block[i:i + 4] for i in range(0, len(block), 4)]
    for i, chunk in enumerate(chunks, 1):
        print_details(f"Input segment {i}", chunk)

    # Combine the segments into 4 pairs for encryption rounds
    combined = [
        concat(chunks[0], chunks[2]),
        concat(chunks[1], chunks[3]),
        concat(chunks[4], chunks[6]),
        concat(chunks[5], chunks[7]),
    ]

    # Apply the Feistel rounds and permutations to each combined segment
    transformed = []
    for index, (subblock, round_key) in enumerate(zip(combined, round_keys), start=1):
        print_details(f"IP input {index}", subblock, 2)
        permuted = initial_permute(subblock)
        print_details(f"Encryption post-IP {index}", permuted, indent=2)
        left, right = split(permuted)
        after_round = feistel_round(left, right, round_key)
        print_details(f"Encryption post-feistel {index}", after_round, indent=3)
        restored = reverse_initial_permute(after_round)
        print_details(f"Encryption post-IP-1 {index}", restored, indent=2)
        transformed.append(restored)

    # Reassemble the transformed segments into the final encrypted block
    output_chunks = [
        transformed[0][:4], transformed[1][:4],
        transformed[0][4:], transformed[1][4:],
        transformed[2][:4], transformed[3][:4],
        transformed[2][4:], transformed[3][4:],
    ]
    result = b"".join(output_chunks)
    return result

# Encrypts hexadecimal plaintext with a hexadecimal key.
def encrypt(plaintext, key):
    """Encrypt hexadecimal plaintext with a hexadecimal key; return hex ciphertext."""
    plaintext = decode_hex(plaintext, "plaintext")
    plaintext = pad_block(plaintext, 32)
    key = decode_hex(key, "key")

    # Encrypt each 32-byte block of the padded plaintext individually using the provided key
    cipherblock_list = [
        encrypt_block(plaintext[i:i + 32], key)
        for i in range(0, len(plaintext), 32)
    ]
    ciphertext = b"".join(cipherblock_list)
    return ciphertext.hex()

# Decrypts one 32-byte block.
def decrypt_block(block, key, key_is_digest=False):
    if len(block) != 32:
        raise ValueError("Block must be exactly 32 bytes")

    # Derive round keys from the master key or digest
    round_keys = preprocess_key(key, key_is_digest)

    # Split the block into 8 segments of 4 bytes each for processing
    chunks = [block[i:i + 4] for i in range(0, len(block), 4)]
    for i, chunk in enumerate(chunks, 1):
        print_details(f"Input segment {i}", chunk)

    # Combine the segments into 4 pairs for decryption rounds
    combined = [
        concat(chunks[0], chunks[2]),
        concat(chunks[1], chunks[3]),
        concat(chunks[4], chunks[6]),
        concat(chunks[5], chunks[7]),
    ]

    # Apply the Feistel rounds and permutations to each combined segment in reverse order
    restored = []
    for index, (subblock, round_key) in enumerate(zip(combined, round_keys), start=1):
        print_details(f"IP input {index}", subblock, 2)
        permuted = initial_permute(subblock)
        print_details(f"Decryption post-IP {index}", permuted, indent=2)
        left_after, right_after = split(permuted)
        function_output = feistel_function(left_after, round_key)
        left = xor_bytes(right_after, function_output)
        right = left_after
        print_details(f"Decryption post-feistel {index}", left + right, indent=3)
        restored_block = reverse_initial_permute(left + right)
        print_details(f"Decryption post-IP-1 {index}", restored_block, indent=2)
        restored.append(restored_block)

    # Reassemble the restored segments into the final decrypted block
    output_chunks = [
        restored[0][:4], restored[1][:4],
        restored[0][4:], restored[1][4:],
        restored[2][:4], restored[3][:4],
        restored[2][4:], restored[3][4:],
    ]
    result = b"".join(output_chunks)
    return result

# Removes and validates block padding.
def unpad_block(data):
    if not data:
        raise ValueError("Cannot unpad empty data")

    padding_length = data[-1]
    if padding_length < 1 or padding_length > 32:
        raise ValueError("Invalid padding")
    if data[-padding_length:] != bytes([padding_length]) * padding_length:
        raise ValueError("Invalid padding")
    result = data[:-padding_length]
    return result

# Decrypts hexadecimal ciphertext with a hexadecimal key.
def decrypt(ciphertext, key):
    """Decrypt hexadecimal ciphertext with a hexadecimal key; return hex plaintext."""
    ciphertext = decode_hex(ciphertext, "ciphertext")
    key = decode_hex(key, "key")
    if len(ciphertext) % 32:
        raise ValueError("Ciphertext length must be a multiple of 32 bytes")

    # Decrypt each 32-byte block of the ciphertext individually using the provided key
    plainblock_list = [
        decrypt_block(ciphertext[i:i + 32], key)
        for i in range(0, len(ciphertext), 32)
    ]
    plaintext = unpad_block(b"".join(plainblock_list))
    return plaintext.hex()


def test_hex_inputs():
    """Run the document's five one-block vectors and check round-trip recovery."""
    test_vectors = (
        (
            "TC-01 all zeros",
            "00" * 32,
            "00" * 32,
        ),
        (
            "TC-02 all ones",
            "FF" * 32,
            "FF" * 32,
        ),
        (
            "TC-03 incremental pattern",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1F",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1F",
        ),
        (
            "TC-04 single-bit change",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1F",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1E",
        ),
        (
            "TC-05 key bit changed",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1E",
            "000102030405060708090A0B0C0D0E0F"
            "101112131415161718191A1B1C1D1E1F",
        ),
    )

    # Run the test vectors and report results
    all_passed = True
    ciphertexts = []
    for test_id, key_hex, plaintext_hex in test_vectors:
        key = decode_hex(key_hex, "master key")
        plaintext = decode_hex(plaintext_hex, "plaintext")
        print(f"\n{test_id}")
        print(f"  Master key: {key.hex().upper()}")
        print(f"  Plaintext:  {plaintext.hex().upper()}")

        # Encrypt and decrypt the block, checking for round-trip correctness
        try:
            print_detail_section("ENCRYPT")
            ciphertext = encrypt_block(plaintext, key, key_is_digest=True)
            print(f"  Ciphertext: {ciphertext.hex().upper()}")
        except Exception as error:
            print(f"  Encryption FAIL: {error}")
            all_passed = False
            ciphertexts.append(None)
            continue
        ciphertexts.append(ciphertext)
        try:
            print_detail_section("DECRYPT")
            decrypted = decrypt_block(ciphertext, key, key_is_digest=True)
            passed = decrypted == plaintext
            print(f"  Decrypted:  {decrypted.hex().upper()}")
            print(f"  Result: {'PASS' if passed else 'FAIL'}")
            all_passed = all_passed and passed
        except Exception as error:
            print(f"  Decryption FAIL: {error}")
            all_passed = False

    # Report bit-change comparisons and invalid input tests
    print("\nBit-change comparisons")
    for i, label in [(3, "TC-03 vs TC-04"), (4, "TC-03 vs TC-05")]:
        if ciphertexts[2] is not None and ciphertexts[i] is not None:
            distance = sum((a ^ b).bit_count() for a, b in zip(ciphertexts[2], ciphertexts[i]))
            print(f"{label}: {distance}/256 bits ({distance/256:.2%})")

    # Report invalid input tests
    for label, action in [("Non-hex input", lambda: decode_hex("GG", "plaintext")),
                          ("Wrong block length", lambda: encrypt_block(b"short", bytes(32), True))]:
        try:
            action()
        except ValueError as error:
            print(f"{label}: PASS (rejected: {error})")
        else:
            print(f"{label}: FAIL (accepted)")
            all_passed = False


    return all_passed


def grover_experiment(n_bits=4):
    """Reduced HBEA search using a classically constructed lookup oracle."""

    # Import Grover dependencies
    import math
    import qiskit
    import matplotlib.pyplot as plt
    from qiskit import QuantumCircuit
    from qiskit.circuit.library import grover_operator
    from qiskit.primitives import StatevectorSampler
    from qiskit.visualization import plot_histogram

    # Configure the search
    shots = 4096
    target = 11
    n_keys = 2 ** n_bits

    # Validate the search parameters
    if not 0 <= target < n_keys or shots < 1:
        raise ValueError('Invalid target or shot count')

    # Prepare the plaintext and key candidates
    plaintext = bytes(range(32))
    global PRINT_DETAILS
    previous_details = PRINT_DETAILS
    PRINT_DETAILS = False
    keys = [sha256(f'candidate-{i}'.encode()).digest() for i in range(n_keys)]

    # Encrypt the target block
    print_detail_section(f"Grover target candidate {target} / ENCRYPT")
    ciphertext = encrypt_block(plaintext, keys[target], key_is_digest=True)

    # Build the marked-candidate list
    marked = []
    for candidate, key in enumerate(keys):
        print_detail_section(f"Grover candidate {candidate} / ORACLE ENCRYPT")
        if encrypt_block(plaintext, key, key_is_digest=True) == ciphertext:
            marked.append(candidate)

    # Restore intermediate output settings
    PRINT_DETAILS = previous_details

    # Display the experiment configuration
    print('\nGrover experiment')
    print('Qiskit version:', qiskit.__version__)
    print('Simulator: StatevectorSampler (local), seed 42')
    print('Search qubits:', n_bits)
    print('Candidates:', n_keys)
    print('Plaintext:', plaintext.hex())
    print('Ciphertext:', ciphertext.hex())
    print('Marked candidates:', marked)
    print('Number of marked states:', len(marked))
    print('Classical HBEA evaluations to build oracle:', n_keys)

    # Require exactly one marked candidate
    if len(marked) != 1:
        raise ValueError('Expected exactly one marked candidate')

    # Construct the oracle circuit
    oracle = QuantumCircuit(n_bits, name='Oracle')
    for candidate in marked:
        zeros = [i for i in range(n_bits) if not (candidate >> i) & 1]

        # Flip qubits corresponding to 0 bits in the candidate
        for i in zeros:
            oracle.x(i)     

        # Apply Hadamard, multi-controlled X, and Hadamard to mark the candidate
        oracle.h(n_bits - 1)
        oracle.mcx(list(range(n_bits - 1)), n_bits - 1)
        oracle.h(n_bits - 1)

        # Restore the qubits to their original state
        for i in zeros:
            oracle.x(i)

    # Calculate the Grover iteration count
    theta = math.asin(math.sqrt(len(marked) / n_keys))
    iterations = math.floor(math.pi / (4 * theta))

    # Build and measure the Grover circuit
    operator = grover_operator(oracle)
    circuit = QuantumCircuit(n_bits)
    circuit.h(range(n_bits))
    for _ in range(iterations):
        circuit.compose(operator, inplace=True)
    circuit.measure_all()
    print('Grover iterations:', iterations)
    print(circuit.draw())

    # Run the quantum simulation
    sampler = StatevectorSampler(seed=42)
    result = sampler.run([circuit], shots=shots).result()
    counts = result[0].data.meas.get_counts()

    # Recover and verify the candidate
    target_bits = format(target, f'0{n_bits}b')
    recovered = int(max(counts, key=counts.get), 2)
    print_detail_section(f"Grover recovered candidate {recovered} / VERIFY ENCRYPT")
    verified = encrypt_block(plaintext, keys[recovered], key_is_digest=True) == ciphertext

    # Display measurement results
    print('\nMeasurement counts:', counts)
    print('Measurement probabilities:', {k: v / shots for k, v in sorted(counts.items())})
    print('Measured success probability:', counts.get(target_bits, 0) / shots)
    print('Theoretical success probability:', math.sin((2 * iterations + 1) * theta) ** 2)
    print('Random guess probability:', 1 / n_keys)
    print('Classical worst-case queries:', n_keys)
    print('Classical average queries (unique uniformly placed target):', (n_keys + 1) / 2)
    print('Recovered candidate:', recovered)
    print('Verification:', 'PASS' if verified else 'FAIL')

    # Display the nominal Grover estimate
    print('Nominal 256-bit Grover query estimate:', math.pi / 4 * 2 ** 128)

    # Save the circuit and histogram
    circuit.draw(output='mpl', filename='grover_circuit.png')
    figure = plot_histogram(counts)
    figure.savefig('grover_results.png', bbox_inches='tight')
    plt.close('all')
    return verified


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(
        description='HBEA functional tests and optional Grover experiment',
        add_help=False
    )
    parser.add_argument('--grover', action='store_true', help='Also run local Qiskit simulation')
    parser.add_argument('--bits', type=int, choices=[4, 6, 8], default=4)
    parser.add_argument('--quiet', action='store_true', help='Suppress intermediate values')
    args = parser.parse_args()
    PRINT_DETAILS = not args.quiet

    # Run the functional tests and optionally the Grover experiment
    if not test_hex_inputs():
        raise SystemExit(1)
    if args.grover and not grover_experiment(args.bits):
        raise SystemExit(1)
