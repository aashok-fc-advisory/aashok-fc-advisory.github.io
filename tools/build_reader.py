"""Build a readable Markdown edition of the article series (used for gitea.com).

Only articles whose release date has passed are written, so a daily run
releases each one on its date. Usage: python tools/build_reader.py OUTPUT_DIR
"""
import glob, json, os, re, shutil, sys
from datetime import datetime, timezone
from markdownify import markdownify

OUT = sys.argv[1]
SITE = "https://aashok-fc-advisory.github.io"
now = datetime.now(timezone.utc)
posts, total = [], 0
for path in sorted(glob.glob("_posts/*.html")):
    fm, body = open(path, encoding="utf-8").read().split("\n---\n", 1)
    get = lambda k: json.loads(re.search(rf"^{k}: (.*)$", fm, re.M).group(1))
    total += 1
    date = datetime.strptime(get("date"), "%Y-%m-%d %H:%M:%S %z")
    if date <= now:
        n = int(re.search(r"^number: (\d+)", fm, re.M).group(1))
        slug = get("permalink").strip("/").split("/")[-1]
        posts.append(dict(n=n, date=date, title=get("title"), desc=get("description"), cat=get("category_name"),
                          cover=get("cover").lstrip("/"), link=SITE + get("permalink"),
                          file=f"articles/{n:03d}-{slug}.md", body=body))
posts.sort(key=lambda p: p["n"])

for d in ("articles", "assets"):
    shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
os.makedirs(f"{OUT}/articles"); os.makedirs(f"{OUT}/assets/covers")

day = lambda d: f"{d.day} {d:%b %Y}"
cell = lambda s: s.replace("|", "\\|")
for i, p in enumerate(posts):
    shutil.copy(p["cover"], f"{OUT}/assets/covers/")
    nav = ["[All articles](../README.md)"]
    if i: nav.insert(0, f"[← Article {posts[i-1]['n']}]({os.path.basename(posts[i-1]['file'])})")
    if i + 1 < len(posts): nav.append(f"[Article {posts[i+1]['n']} →]({os.path.basename(posts[i+1]['file'])})")
    text = markdownify(p["body"], heading_style="ATX", bullets="-").strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    open(f"{OUT}/{p['file']}", "w", encoding="utf-8").write(
        f"# {p['title']}\n\n![{p['title']}](../{p['cover']})\n\n*{p['desc']}*\n\n"
        f"**Article {p['n']} of {total}** · {p['cat']} · {day(p['date'])} · Aashok Kumar Sharma\n\n---\n\n{text}\n\n---\n\n"
        f"[Read on the website]({p['link']})\n\n" + " · ".join(nav) + "\n")

rows = "\n".join(f"| {p['n']} | [{cell(p['title'])}]({p['file']}) | {cell(p['cat'])} | {day(p['date'])} |" for p in reversed(posts))
last = posts[-1]
open(f"{OUT}/README.md", "w", encoding="utf-8").write(f"""# Aashok F&C Advisory: the {total}-part practitioner series

Practical articles on finance, accounting, tax and compliance by Aashok Kumar Sharma, for business owners, CFOs and practitioners. A new article is added every day at about 4:35 PM IST.

[![{last['title']}]({last['cover']})]({last['file']})

**Latest: [Article {last['n']}: {last['title']}]({last['file']})**

## Articles ({len(posts)} of {total} published)

| No. | Article | Topic | Published |
|---:|---|---|---|
{rows}

## Contact

- Website: <{SITE}>
- Newsletter: <https://aashokfcadvisory.substack.com>
- Book a consultation: <https://calendly.com/aashok_fc_advisory>
- LinkedIn: <https://www.linkedin.com/company/aashok-fc-advisory>
- Email: <AashokFCAdvisory@gmail.com>

*These articles are general information and education only, not legal, tax, investment or accounting advice.*
""")
print(f"{len(posts)} of {total} articles released")
