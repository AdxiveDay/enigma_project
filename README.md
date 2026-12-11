# Enigma Project

A text-based three-rotor Enigma I simulator (Phase 1) and a simplified,
Bombe-inspired codebreaker (Phase 2). Python 3.10+, standard library only.

## Files

| File | Contents |
|---|---|
| `enigma_starter_simplified.py` | Phase 1 simulator |
| `classic_ciphers.py` | Caesar, substitution and Vigenere (Part A) |
| `bombe_starter_simplified.py` | Phase 2 codebreaker |
| `run_intercepts.py` | Solves intercepts A and B |
| `test_*.py` | Public tests and my own tests |
| `REPORT.md` | Phase 2 results |

## Run

    python enigma_starter_simplified.py
    python run_intercepts.py
    python -m unittest -v

## Limitations

- Only rotors I, II, III and reflector B; ring settings are fixed at A.
- Only letters A-Z are processed.
- The Phase 2 search is not a faithful Turing-Welchman Bombe. A surviving
  stop is only a partial hypothesis until it is checked by decryption.
- This is a historical cipher and is not secure encryption.
