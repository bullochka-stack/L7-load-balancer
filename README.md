# Build Your Own Load Balancer

[![shipthatcode — Build Your Own Load Balancer](https://api.shipthatcode.com/cert/c096659f997dbdad50ac01824dbe62d1.svg)](https://shipthatcode.com/courses/build-load-balancer)

My working repo for [Build Your Own Load Balancer](https://shipthatcode.com/courses/build-load-balancer) on [shipthatcode.com](https://shipthatcode.com) — built lesson by lesson in my own editor.

## The lesson loop

1. Read the lesson on shipthatcode, write your code in `main.py` here.
2. Test locally against **the lesson you're on**: `./run_tests.sh 01`, `./run_tests.sh 02`, and so on. On Windows, run this inside Git Bash. (A bare `./run_tests.sh` runs every lesson's tests, which is only useful on courses where one program answers all of them — see below.)
3. When it passes: `git add -A && git commit -m "lesson 01" && git push`
4. Hit **Check my solution** on the lesson page — shipthatcode pulls this repo and grades it against the full suite, including hidden tests.

## How this repo is laid out

- `main.py` — the program you're grading right now.
- `tests/` — the public test cases per lesson (`tests/01-…/1.in` → expected `1.out`).
- `run_tests.sh` — the local runner. `.shipthatcode.json` tells the grader what this repo is; don't delete either.

