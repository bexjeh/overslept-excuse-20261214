# The Funniest Excuse You Overslept With

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![GitHub bexjeh/overslept-excuse-20261214](https://img.shields.io/badge/GitHub-bexjeh%2Foverslept--excuse--20261214-black)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-green)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

A one-line entry for the make.fun bounty "The Funniest Excuse You Overslept
With": a tiny Python program that writes the funniest oversleeping excuse —
involving a cat, a phone, nine snoozed alarms, and an apology that ran
till noon — to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` reads the output directory from the `MAKEFUN_OUTPUT_DIR`
environment variable (falling back to `/output`), creates it if needed,
and writes one UTF-8 line (1–120 characters) to `entry.txt` inside it.
No dependencies beyond Python 3.

## License

MIT — see [LICENSE](LICENSE).
