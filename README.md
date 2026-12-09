# shortest-path-blitz-solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/usahasampingan/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/usahasampingan/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact shortest-path solver for the Shortest Path Blitz bounty. It reads one case from `/input/<id>.in` (N nodes, M directed edges with weights 0..10^12, Q queries) and writes one exact integer distance per query to `/output/<id>.out` (-1 when unreachable, 0 when source equals target). It runs Dijkstra with a binary heap once per distinct query source, grouping all queries that share a source and stopping as soon as every target asked from that source is settled. Input is parsed with a single C-level split and integer conversion, distances use a generation-stamped array so no O(N) distance list is allocated per source, and a case with no edges is answered without any search. All arithmetic is exact Python integers, so answers above 2^53 stay exact. Pure Python 3.13 standard library, no network.

## Run it

```sh
python3 main.py
```

The grader mounts the case at `/input/<id>.in` and reads the answers from `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqbg0791&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
