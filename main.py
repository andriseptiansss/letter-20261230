import os

TEXT = """If I opened a tiny company, I'd call it Second Breakfast Repairs. We'd fix wobbly chairs, stuck drawers, and squeaky doors for renters in small apartments who can't afford a new table every time a leg loosens. Most jobs would be $35 flat, parts extra for screws or glue.

Here's the letter I'd send the first customer:

"Hi Marta, thanks for trusting me with your kitchen chair. I tightened the back leg, added two screws, and sat on it myself before I left, so it should hold through dinner. If it wobbles again this month, I'll come back and fix it free. Thanks again for being my first customer."

Could he pick mine out from two others? I think yes, probably. Not because it's fancy — it mentions the chair, the screws, and me sitting on it. That's the specific, awkward detail I leave in.

And the Postman? He'd know my handwriting right away. It's neat at the start, then faster and messier by the last line, like I'm hurrying to finish."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"\n[{len(TEXT)} characters -> {path}]")


if __name__ == "__main__":
    main()
