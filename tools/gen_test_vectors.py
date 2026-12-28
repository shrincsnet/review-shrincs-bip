from typing import Optional
from impl import shrincs
from binascii import hexlify, unhexlify
import csv
import os
from os import path

def write_file_fingerprint(fpath: str):
  """
  Write the SHA256 hash of a file to `fpath + '.fp'`.
  Warning: reads the entire file into memory.
  """
  with open(fpath, 'rb') as fh:
    fingerprint = shrincs.sha256(fh.read())
  with open(fpath + '.fp', 'wb') as fh:
    fh.write(hexlify(fingerprint) + b'\n')


class KeygenVectorInput:
  """The inputs to deterministically generate a keygen test vector."""
  def __init__(self, seed: bytes, balanced: bool, depth: int):
    self.seed = seed
    self.balanced = balanced
    self.depth = depth

KEYGEN_TEST_VEC_INPUTS = [
  KeygenVectorInput(seed=b"bxmss-5", balanced=True, depth=5),
  KeygenVectorInput(seed=b"bxmss-8", balanced=True, depth=8),
  KeygenVectorInput(seed=b"uxmss-5", balanced=False, depth=5),
  KeygenVectorInput(seed=b"uxmss-6", balanced=False, depth=6),
  KeygenVectorInput(seed=b"uxmss-8", balanced=False, depth=8),
  KeygenVectorInput(seed=b"uxmss-255", balanced=False, depth=255),
]

def generate_keygen_vectors() -> None:
  rows = []
  for inp in KEYGEN_TEST_VEC_INPUTS:
    structure = bytes([shrincs.FXMSS_SHAPE_BALANCED, inp.depth]) if inp.balanced else \
                bytes([shrincs.FXMSS_SHAPE_UNBALANCED, inp.depth])
    derived = shrincs.sha256(inp.seed + b"1") + shrincs.sha256(inp.seed + b"2")
    keypair = shrincs.shrincs_keygen(derived[:48], structure)
    if isinstance(keypair, shrincs.Err):
      raise ValueError(f'key generation rejected tree structure {structure.hex()}: {keypair.error!r}')
    seckey, pubkey = keypair
    row = [derived[:48], structure, seckey, pubkey]
    rows.append([hexlify(x).decode() for x in row])

  vec_path = path.join('vectors', 'keygen.csv')
  with open(vec_path, 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['seed', 'structure', 'seckey', 'pubkey'])
    w.writerows(rows)
  write_file_fingerprint(vec_path)

class SignVectorInput:
  """The inputs to deterministically generate a valid signature test vector."""
  def __init__(
    self,
    message: bytes,
    ctx: bytes,
    seckey: bytes,
    state_ctr: Optional[int],
    opt_rand: Optional[bytes],
  ):
    self.message = message
    self.ctx = ctx
    self.seckey = seckey
    self.state_ctr = state_ctr
    self.opt_rand = opt_rand

SIGNATURES_VALID_TEST_VEC_INPUTS = [
  # UXMSS depth 6, first leaf
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"9808b8a20a3985fe718939c9346d8965" +
      b"d46620508f040f53774de8070795a061" +
      b"759a6b5e090187b5ec68cd47e03b7339" +
      b"b001fdf281e15e0cdf8f43c54ebc8a96" +
      b"0006" +
      b"08aaad9493ab2c607c3c3addfa746b6b"
    ),
    state_ctr=0,
    opt_rand=None
  ),

  # UXMSS depth 6, third leaf
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"9808b8a20a3985fe718939c9346d8965" +
      b"d46620508f040f53774de8070795a061" +
      b"759a6b5e090187b5ec68cd47e03b7339" +
      b"b001fdf281e15e0cdf8f43c54ebc8a96" +
      b"0006" +
      b"08aaad9493ab2c607c3c3addfa746b6b"
    ),
    state_ctr=2,
    opt_rand=None
  ),

  # BXMSS depth 5, 23rd leaf
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"659f1db58b8e2d879fc3915ba778c93b" +
      b"62262cbc144bf4707d0705780ba2e2e8" +
      b"fd88bc133af444b91aa77bcd01bd27dd" +
      b"a8750154f486a3e00a563d51d96729ad" +
      b"0105" +
      b"d5dab9e1d2e67006791e40f0a8e5f1a9"
    ),
    state_ctr=22,
    opt_rand=None
  ),

  # Stateless
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"9808b8a20a3985fe718939c9346d8965" +
      b"d46620508f040f53774de8070795a061" +
      b"759a6b5e090187b5ec68cd47e03b7339" +
      b"b001fdf281e15e0cdf8f43c54ebc8a96" +
      b"0006" +
      b"08aaad9493ab2c607c3c3addfa746b6b"
    ),
    state_ctr=None,
    opt_rand=None
  ),

  # UXMSS depth 255, 65th leaf: index 1 at depth 65, exceeding FXMSS_INDEX_BITS.
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"da5224d25101b32ec768fe5d206ec439" +
      b"c1fd6eedad5b4f07ead77a8a36b1158b" +
      b"18c9d2e2458f0582e6c6b00c8730d32e" +
      b"4f1e1570c8dba6513f40863fb1182bd0" +
      b"00ff" +
      b"3f9abe47a311611b9c19528571e21f23"
    ),
    state_ctr=64,
    opt_rand=None
  ),

  # UXMSS depth 255, 255th leaf: index 1 at depth 255
  SignVectorInput(
    message=b"hello",
    ctx=b"",
    seckey=unhexlify(
      b"da5224d25101b32ec768fe5d206ec439" +
      b"c1fd6eedad5b4f07ead77a8a36b1158b" +
      b"18c9d2e2458f0582e6c6b00c8730d32e" +
      b"4f1e1570c8dba6513f40863fb1182bd0" +
      b"00ff" +
      b"3f9abe47a311611b9c19528571e21f23"
    ),
    state_ctr=254,
    opt_rand=None
  ),
]

def generate_signatures_valid_test_vectors() -> None:
  rows = []
  for fixture_number, inp in enumerate(SIGNATURES_VALID_TEST_VEC_INPUTS, start=1):
    signature = shrincs.shrincs_sign(
      inp.message,
      inp.ctx,
      inp.seckey,
      inp.state_ctr,
      inp.opt_rand
    )
    if isinstance(signature, shrincs.Err):
      raise ValueError(f'signing failed for signature vector {fixture_number}: {signature.error!r}')

    pubkey = shrincs.shrincs_pubkey_from_seckey(inp.seckey)
    if not shrincs.shrincs_verify(inp.message, signature, inp.ctx, pubkey):
      raise ValueError(f'verification failed for signature vector {fixture_number}')

    rows.append([
      hexlify(inp.seckey).decode(),
      hexlify(pubkey).decode(),
      hexlify(inp.message).decode(),
      hexlify(inp.ctx).decode(),
      '' if inp.opt_rand is None else hexlify(inp.opt_rand).decode(),
      '' if inp.state_ctr is None else inp.state_ctr,
      hexlify(signature).decode(),
    ])

  vec_path = path.join('vectors', 'signatures_valid.csv')
  with open(vec_path, 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['seckey', 'pubkey', 'message', 'ctx', 'opt_rand', 'state_ctr', 'signature'])
    w.writerows(rows)
  write_file_fingerprint(vec_path)

class InvalidSignatureVector:
  """A signature that must be rejected when verified with `ctx` against `pubkey`."""
  def __init__(self, pubkey: bytes, message: bytes, ctx: bytes, signature: bytes, reason: str):
    self.pubkey = pubkey
    self.message = message
    self.ctx = ctx
    self.signature = signature
    self.reason = reason

# Signature layout assumed for the stateful mutations: one header byte, a 16-byte
# randomizer, the big-endian leaf_index bytes, then the 2-byte grinding counter
# followed by the WOTS+C chain values.
SF_LEAF_INDEX_OFFSET = 1 + 16

def _sign_or_raise(message: bytes, ctx: bytes, seckey: bytes, state_ctr: Optional[int], label: str) -> bytes:
  signature = shrincs.shrincs_sign(message, ctx, seckey, state_ctr, None)
  if isinstance(signature, shrincs.Err):
    raise ValueError(f'signing failed for {label}: {signature.error!r}')
  return signature

def build_invalid_signature_vectors() -> list:
  """
  Builds signatures that verification must reject. Every vector is checked with
  `shrincs_verify` here, and the unmodified signature is checked to be valid first.
  """
  message = b"hello"
  vectors = []

  def add(seckey: bytes, ctx: bytes, signature: bytes, reason: str) -> None:
    pubkey = shrincs.shrincs_pubkey_from_seckey(seckey)
    if shrincs.shrincs_verify(message, signature, ctx, pubkey):
      raise ValueError(f'invalid vector unexpectedly verified: {reason}')
    vectors.append(InvalidSignatureVector(pubkey, message, ctx, signature, reason))

  deep_key = SIGNATURES_VALID_TEST_VEC_INPUTS[4].seckey      # unbalanced, depth 255
  balanced_key = SIGNATURES_VALID_TEST_VEC_INPUTS[2].seckey  # balanced, depth 5
  stateless_key = SIGNATURES_VALID_TEST_VEC_INPUTS[3].seckey

  # 1. leaf_index with a bit set at position leaf_depth (beyond the valid range).
  #    On the unbalanced tree, state counter d - 1 gives a leaf at depth d.
  for depth in (5, 6, 9, 12, 33, 63):
    signature = _sign_or_raise(message, b"", deep_key, depth - 1, f'leaf depth {depth}')
    index_len = (depth + 7) // 8
    pos = SF_LEAF_INDEX_OFFSET + index_len - 1 - depth // 8
    mutated = bytearray(signature)
    mutated[pos] ^= 1 << (depth % 8)
    add(deep_key, b"", bytes(mutated), f'leaf_index high bit at leaf_depth {depth}')

  # 2. One flipped bit in each WOTS+C chain value, with the grinding counter intact.
  #    This reaches both zero-step (digit 15) and full-length (digit 0) chains.
  signature = _sign_or_raise(message, b"", balanced_key, 22, 'balanced depth 5 leaf 22')
  if not shrincs.shrincs_verify(message, signature, b"", shrincs.shrincs_pubkey_from_seckey(balanced_key)):
    raise ValueError('unmodified balanced signature did not verify')
  chains_offset = SF_LEAF_INDEX_OFFSET + 1 + 2  # one leaf_index byte at depth 5, then the counter
  for chain in range(shrincs.WOTS_C_CHAIN_COUNT):
    mutated = bytearray(signature)
    mutated[chains_offset + 16 * chain] ^= 1
    add(balanced_key, b"", bytes(mutated), f'corrupted WOTS+C chain {chain} with valid counter')

  # 3. Same message, signed under one context and verified under another.
  ctx255 = b"c" * 255
  ctx255_alt = b"c" * 254 + b"d"
  pairs = [
    (b"", b"a"),
    (b"a", b""),
    (b"a", b"b"),
    (b"", ctx255),
    (ctx255, b""),
    (ctx255, b"a"),
    (ctx255, ctx255_alt),
  ]
  for path_name, seckey, state_ctr in (('stateful', balanced_key, 22), ('stateless', stateless_key, None)):
    signed = {}
    for signing_ctx, verify_ctx in pairs:
      if signing_ctx not in signed:
        signed[signing_ctx] = _sign_or_raise(
          message, signing_ctx, seckey, state_ctr, f'{path_name} ctx length {len(signing_ctx)}'
        )
      add(seckey, verify_ctx, signed[signing_ctx],
          f'context mismatch on {path_name} path: signed length {len(signing_ctx)}, verified length {len(verify_ctx)}')

  return vectors

def generate_signatures_invalid_test_vectors() -> None:
  rows = []
  for vec in build_invalid_signature_vectors():
    rows.append([
      hexlify(vec.pubkey).decode(),
      hexlify(vec.message).decode(),
      hexlify(vec.ctx).decode(),
      hexlify(vec.signature).decode(),
      vec.reason,
    ])

  vec_path = path.join('vectors', 'signatures_invalid.csv')
  with open(vec_path, 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['pubkey', 'message', 'ctx', 'signature', 'reason'])
    w.writerows(rows)
  write_file_fingerprint(vec_path)

def generate_test_vectors():
  os.makedirs('vectors', exist_ok=True)
  generate_keygen_vectors()
  generate_signatures_valid_test_vectors()
  generate_signatures_invalid_test_vectors()

if __name__ == "__main__":
  generate_test_vectors()
