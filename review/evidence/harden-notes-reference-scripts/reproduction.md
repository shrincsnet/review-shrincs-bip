# Reproduction — Add missing input validation to the notes' Python and C++ reference tools

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_reference_input_limits.py`

## Cited source locations

- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:85-87` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:362-378` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:498-524` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.c:25-27` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.c:79-132` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.csv:1-157` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/vectors/faults.py:90-91` — FND-223233
- `bip-XXXX.md:549-556` — FND-223233
- `bip-XXXX.md:2835-2860` — FND-223233
- `bip-XXXX.md:2886-2908` — FND-223233
- `bip-XXXX.md:3147-3150` — FND-223233
- `bip-XXXX.md:3265-3268` — FND-223233
- `bip-XXXX.md:3345` — FND-223233
- `impl/shrincs.py:39-46` — FND-223233
- `impl/shrincs.py:1592-1669` — FND-223233
- `impl/shrincs.py:1834-1835` — FND-223233
- `impl/shrincs.py:1917-1918` — FND-223233
- `SHRINCS.md:3148-3150` — FND-223233
- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:439-519` (`fxmss_node, leaf_index_size, shrincs_keygen, shrincs_sf_leaf_select, shrincs_sign`) — FND-236987
- `notes/000011-bitcoin-upgrade/scripts/shrincs/answers.py:46-52` (`Invalid structure checks tested on shrincs_keygen only`) — FND-236987
- `notes/000011-bitcoin-upgrade/lean/tools/sign.py:9-41` (`SPARSE = 2 test helper monkeypatching fxmss_node and shrincs_sf_leaf_select`) — FND-236987
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.c:105-132` (`shrincs_verify routing sig.p[0] == 255 to stateless()`) — FND-236987
- `bip-XXXX.md:2311-2316` (`Depth zero MUST NOT and shrincs_sign rejection`) — FND-236987
- `bip-XXXX.md:3199-3205` (`shrincs_sign InvalidFxmssStructure checks`) — FND-236987
- `impl/shrincs.py:1751-1769` (`shrincs_sf_leaf_select structure asserts`) — FND-236987
- `impl/shrincs.py:1844-1850` (`shrincs_sign InvalidFxmssStructure validation`) — FND-236987
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:145-146` — FND-235409
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:193-199` — FND-235409
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:448-453` — FND-235409
- `notes/000011-bitcoin-upgrade/scripts/frontier/search.py:165-170` — FND-235409
- `bip-XXXX.md:403-404` — FND-235409
- `bip-XXXX.md:3444-3446` — FND-235409

## Suggested fix for FND-223233

Add the same len(ctx) > 255 rejection at entry to slh_dsa_sign and slh_dsa_verify, before encode_message.

## Suggested fix for FND-236987

Validate the shape and depth bytes at the start of the signing function using the same bounds checked during key generation, reject invalid structures in the leaf selector, add signing refusal checks to the answer script, and adapt the sparse-tree vector generator.

## Suggested fix for FND-235409

Assert the product bound at startup, or reject sets whose digits exceed the
digest, so the tool fails loudly instead of shifting by a negative count.
