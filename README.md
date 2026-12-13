# Funniest One-Line Review of Being Human Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/akdeaso/being-human-review/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/akdeaso/being-human-review/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

Entry for the [make.fun](https://make.fun) bounty
[Funniest One-Line Review of Being Human Wins](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b):
one product review of being human, a single sentence of at most 25 words
closing with a star rating.

## The line

> Would not buy again: hiccups, a diaphragm glitch cured only by jump scares; tech support shouts 'boo', so minus three stars — ★★☆☆☆

One sentence, 23 words, 131 characters: a disappointed customer's review
where the body's only hiccup cure is a jump scare, so the rating itself
does the arithmetic.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Before writing it validates the text:
non-empty, a single line, no control characters, within the bounty gate
of 1–180 characters, at most 25 words, and closing with a five-star
rating.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
