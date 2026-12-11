# Phase 2 Report

## Intercept A (plugboard disabled, rotor order I-II-III)

- Ciphertext: `CLLRHUOGSYSDBJNMEBPBEVSGHYBSB`
- Crib: `WETTERVORHERSAGE`
- Valid crib offsets: 0, 2, 3, 4, 7, 8, 11, 13
- Keys searched: 17,576 starting windows
- Matches: exactly one, windows `MCK` at offset 0 (also when all offsets are searched)
- Plaintext: `WETTERVORHERSAGEFOLGTAMMORGEN`
- Time: about 1.5 s (offset 0), 2.1 s (all offsets)

## Intercept B (unknown plugboard)

- Ciphertext: `PBFOFEPATRCLANWUMDYLLECSCMBTU`
- Test letter: `E` (degree 5)
- Hypotheses tested: 3 windows x 26 partners = 78, in about 0.04 s
- Surviving stops: one, windows `PRA`, S(E)=N
- Inferred pairs: AT, EN, RS
- Letters inferred as unplugged: B, C, F, H, L, O, U
- Menu edges: 13 checked, 3 unresolved
- Check: using AT, EN, RS as the whole plugboard reproduces the crib and decrypts to
  `WETTERVORHERSAGEFOLGTAMMORGEN`

## Checks

A candidate was accepted only after a fresh machine decrypted the full ciphertext,
the crib appeared at its offset, and the text after the crib also read as German
(`FOLGTAMMORGEN`, "follows tomorrow morning"). That trailing text was not used in
the search, so it is independent evidence.

## Reflections

Design Overview: There is four main parts

1. crib_alignments: mainly part is to find where the crib can be placed in the ciphertext, if there is the same letter at the same position we cut it off because Enigma never encrypt a letter to itself.
2. CribMenu: mainly part is to connect the letters between crib and ciphertext including with 2 main methods 1. degrees, to count how many times each letter is connected 2. suggested_test_letter, to get the letter that is connected the most
3. BombeSimulator: mainly part is to search the settings of Enigma including with 3 main methods 1. search_no_plugboard, to try all 17,576 rotor positions and return all of the matches 2. propagate, to guess one plugboard pair and find the other pairs from it, if they are conflict then raise error 3. run_menu, to try all 26 guesses with each rotor position and keep only the one that pass
4. CandidateChecker: mainly part is to decrypt the full message with the settings and check that the crib is there or not

How to test and run your code: I've test the code with unittest and all 27 tests are passed. Then I run run_intercepts.py, I found that intercept A is MCK and intercept B is PRA with AT, EN, RS, and both of them give the same message WETTERVORHERSAGEFOLGTAMMORGEN.

What I learned: Without plugboard we can try all of the positions and it use only about 2 seconds. But with plugboard there is too many ways to try, so we use the conflict to cut off the wrong one, from 78 guesses there is only 1 left. But it is not the full key yet because 3 edges are not checked, so we still have to decrypt the full message to make sure.