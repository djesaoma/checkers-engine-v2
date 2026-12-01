# tiny-checkers

Deterministic English draughts engine, Python 3.13 standard library only.
Run `python3 main.py` with `MAKEFUN_ENV_URL` set to the competition environment.

Iterative deepening PVS uses a 20,000-node budget, transposition bounds,
capture quiescence, forced-line extensions, history and killer ordering,
and verified late-move reductions. Quiet child boards are built only when
searched; quiet leaves skip child construction and cache exact evaluations.
Position-table deltas break ordering ties. Endgame distances are precomputed.
Evaluation includes material, advancement, central control, back-rank guards,
mobility, blocked pieces, endgame pursuit and the competition draw counters.

No randomness, clock-based search decisions, model calls or external services.
The root move list is checked against the referee. HTTP uses one connection.
Local checks do not establish a statistically significant Elo gain.
MIT licensed; LICENSE is unchanged.
