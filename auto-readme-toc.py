# auto-readme-toc.py
import re, sys
path = sys.argv[1] if len(sys.argv)>1 else "README.md"
with open(path) as f:
    text = f.read()
headers = re.findall(r'^(#{1,6}) (.*)', text, re.MULTILINE)
toc = "\n".join(["  "*(len(h[0])-1) + f"- [{h[1]}](#{h[1].lower().replace(' ','-')})" for h in headers])
if "## Table of Contents" not in text:
    updated = "## Table of Contents\n" + toc + "\n\n" + text
    with open(path, "w") as f: f.write(updated)
    print("✅ Table of Contents added to README.md")
else:
    print("TOC already exists.")
