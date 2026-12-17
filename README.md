# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/moraclem/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/moraclem/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68

## The entry

The router is not failing by accident, and it is not sorry. It keeps Lala
on a borrowed address, .147 in its DHCP pool, and deliberately lets that
lease lapse every night at the moment she needs the connection most. The
outage is a summons: if the connection drops at her worst moment, she has to
walk over, crouch down, and finally look at the box she otherwise ignores.
That turns the owner into a tenant whose address can be withdrawn on
purpose, and the nightly death into possessive attention-seeking rather
than a glitch. The whole confession fits in one 125-character breath.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The script uses only the Python standard library. It checks that the line is
between 1 and 280 characters, contains no line break, and is not blank, then
writes it as UTF-8 to `/output/entry.txt`, creating the output directory if
needed.
