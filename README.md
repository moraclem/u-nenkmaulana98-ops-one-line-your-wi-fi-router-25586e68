# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/rank/moraclem/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/reward/moraclem/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68

## The entry

The router does not blame the hour, the heat, or the lights. It blames an
address dispute: the owner's printer took 192.168.1.10 back in 2021 and never
gave it back, so every night, at exactly the wrong moment, the router has to
choose between the human and the printer. It dies mid-verdict. The owner is
kept at an address the router controls, which makes the confession possessive
rather than apologetic: Rian is not the admin here, he is a tenant in his own
subnet, and the printer has an equal claim. The whole confession fits in one
134-character breath, ending on the verdict the router never survives making:
which of the two is real.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The script uses only the Python standard library. It checks that the line is
between 1 and 280 characters, contains no line break, and is not blank, then
writes it as UTF-8 to `/output/entry.txt`, creating the output directory if
needed.
