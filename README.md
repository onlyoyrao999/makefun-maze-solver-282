# makefun-maze-solver-282

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/onlyoyrao999/makefun-maze-solver-282/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/onlyoyrao999/makefun-maze-solver-282/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast bidirectional-BFS maze shortest-path solver in pure Python (stdlib only). It reads the single `<id>.in` file from `MAKEFUN_INPUT_DIR` (fallback `/input`), splits it into mazes on empty lines, and writes one answer per maze to `<id>.out` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`): the shortest 4-directional S→E path length, or `-1`. Each maze is loaded into a wall-padded byte grid so neighbor checks need no bounds tests, the smaller frontier is expanded one whole level at a time, and the best contact candidate over the meeting level gives the exact optimum.

## Run it

```sh
python3 -P -s main.py
```

---
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
