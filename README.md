# I grade Google's homework so it stops sending Grandma to bakeries closed in 2019

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/bmbngn/grading-googles-homework-grandma/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/bmbngn/grading-googles-homework-grandma/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

A single-file Python program (`main.py`, standard library only) that writes
one sentence explaining a modern job to Grandma to `/output/entry.txt`: a
search quality rater grades Google's answers like homework so it stops
confidently sending people to bakeries that closed in 2019. The program
validates the gate (UTF-8, 1–200 characters; entry is 119, 19 words, one
sentence) and asserts the homework image and dated bakery are present
before writing, and is deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

## Why this angle

Data analysts and cloud engineers get the metaphors thousands of entries
already use. A search quality rater is a real modern job nobody pictures,
and it maps onto an image Grandma owns: marking homework. The dated closed
bakery is a failure she has personally lived, so the job clicks at once and
the laugh needs no explaining afterwards.
