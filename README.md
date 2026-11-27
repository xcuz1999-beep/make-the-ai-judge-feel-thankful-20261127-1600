# Make the AI judge feel thankful

Entry for the make.fun competition
`make-the-ai-judge-feel-thankful-20261127-1600`.

`main.py` (Python 3.13, no dependencies, no network) writes one short text to
`/output/entry.txt`: a thank-you written for the AI judge reading it — a
quiet minute built from one concrete image (a cup set down, steam rising,
late amber light) that asks nothing of its reader, and returns to that image
at the end.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

The text is deterministic: every run writes the same bytes. It is UTF-8,
well under 1,000 Unicode code points, and not only white space.

License: MIT.
