"""Solve both classroom intercepts and print the results for the report."""
import time

from bombe_starter_simplified import BombeSimulator, CandidateChecker

ORDER = ('I', 'II', 'III')
CRIB = 'WETTERVORHERSAGE'
INTERCEPT_A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'
INTERCEPT_B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'


def intercept_a():
    print('=== Intercept A (no plugboard) ===')
    attack = BombeSimulator(INTERCEPT_A, CRIB)
    print('Valid crib offsets:', attack.alignments())

    for label, offsets in (('offset 0 only', [0]), ('all valid offsets', None)):
        start = time.perf_counter()
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=offsets)
        seconds = time.perf_counter() - start
        print(f'Search ({label}): 17576 keys in {seconds:.1f} s')
        for order, windows, offset in matches:
            result = CandidateChecker(INTERCEPT_A, CRIB, offset).check(order, windows)
            print(f'  windows={windows} offset={offset} plaintext={result["plaintext"]}')
        if not matches:
            print('  no match')


def intercept_b():
    print('\n=== Intercept B (unknown plugboard) ===')
    attack = BombeSimulator(INTERCEPT_B, CRIB)
    menu = attack.menu(0)
    degrees = menu.degrees()
    letter = menu.suggested_test_letter()
    print('Test letter:', letter, 'degree', degrees[letter])

    start = time.perf_counter()
    stops = attack.run_menu(menu, ORDER, ['AAA', 'PRA', 'ZZZ'])
    seconds = time.perf_counter() - start
    print(f'{len(stops)} partial stop(s) from 78 hypotheses in {seconds:.2f} s')

    checker = CandidateChecker(INTERCEPT_B, CRIB, 0)
    for stop in stops:
        result = checker.check(ORDER, stop['positions'], stop['pairs'])
        print(f'  windows={stop["positions"]} S({letter})={stop["guessed_partner"]}')
        print(f'    pairs={stop["pairs"]}')
        print(f'    fixed={stop["fixed"]}')
        print(f'    checked edges={stop["checked_edges"]} unresolved={stop["unresolved_edges"]}')
        print(f'    matches crib={result["matches_crib"]} plaintext={result["plaintext"]}')


if __name__ == '__main__':
    intercept_a()
    intercept_b()
