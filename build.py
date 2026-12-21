import json, re, glob, os
from datetime import datetime

# ---- Series grouping: first match wins, so order matters ----
SERIES = [
    ("Journey So Far Interviews", ["journey so far"]),
    ("Splunk", ["splunk"]),
    ("OWASP Top 10", ["owasp"]),
    ("Hands-on Tools", ["metasploit", "nmap", "wireshark", "kali", "sherlock"]),
    ("Incident Response", ["incident response"]),
    ("Cryptography", ["cryptography"]),
    ("Networking", ["networking", "ip address", "ipv4", "subnetting", "cidr"]),
    ("Cybersecurity Fundamentals", ["cybersecurity", "cia triad", "authentication",
                                    "kill chain", "risk management", "teaser"]),
]
# Order the series appear on the home page
ORDER = ["Cybersecurity Fundamentals", "Networking", "Cryptography",
         "Incident Response", "OWASP Top 10", "Hands-on Tools", "Splunk",
         "Journey So Far Interviews", "Other"]


def get_series(title):
    t = title.lower()
    for name, keywords in SERIES:
        if any(k in t for k in keywords):
            return name
    return "Other"


def esc(s):
    """Escape pipes so Markdown doesn't turn text into tables."""
    return s.replace("|", "\\|")


def clean_vtt(path):
    lines, last = [], ""
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if (not line or line.startswith(("WEBVTT", "Kind:", "Language:"))
                    or "-->" in line or line.isdigit()):
                continue
            line = re.sub(r"<[^>]+>", "", line)
            if line and line != last:
                lines.append(line)
                last = line
    text = " ".join(lines)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    paras = [" ".join(sentences[i:i + 5]) for i in range(0, len(sentences), 5)]
    return "\n\n".join(paras)


def slugify(s):
    s = re.sub(r"[^\w\s-]", "", s.lower())
    return re.sub(r"[\s_-]+", "-", s).strip("-")[:60]


# ---- Pass 1: load all videos ----
videos = []
for info_path in sorted(glob.glob("raw/*.info.json")):
    with open(info_path, encoding="utf-8") as f:
        d = json.load(f)

    if d.get("_type") in ("playlist", "multi_video") or not d.get("upload_date"):
        print("Skipping:", info_path)
        continue

    vid = d["id"]
    title = d["title"]
    date = datetime.strptime(d["upload_date"], "%Y%m%d").strftime("%Y-%m-%d")

    vtt = glob.glob(f"raw/{vid}.*.vtt")
    txt = f"raw/{vid}.txt"
    if os.path.exists(txt):
        transcript = open(txt, encoding="utf-8").read()
    elif vtt:
        transcript = clean_vtt(vtt[0])
    else:
        transcript = "_No transcript available._"

    videos.append({
        "id": vid,
        "title": title,
        "date": date,
        "url": f"https://www.youtube.com/watch?v={vid}",
        "description": d.get("description", "") or "",
        "tags": d.get("tags") or [],
        "chapters": d.get("chapters") or [],
        "transcript": transcript,
        "series": get_series(title),
        "file": f"{date}-{slugify(title)}.md",
    })

# ---- Group by series, oldest first inside each series ----
groups = {}
for v in videos:
    groups.setdefault(v["series"], []).append(v)
for name in groups:
    groups[name].sort(key=lambda v: v["date"])

# ---- Pass 2: write video pages into one folder per series ----
for name, items in groups.items():
    folder = slugify(name)
    os.makedirs(f"videos/{folder}", exist_ok=True)

    for i, v in enumerate(items):
        v["folder"] = folder

        chapters = ""
        for c in v["chapters"]:
            t = int(c["start_time"])
            stamp = f"{t // 3600:02d}:{(t % 3600) // 60:02d}:{t % 60:02d}"
            chapters += f"- [{stamp}]({v['url']}&t={t}s) {c['title']}\n"

        tags = ", ".join(v["tags"])
        safe_title_yaml = v["title"].replace('"', "'")
        desc = v["description"].replace("\n", "  \n")

        md = f"""---
title: "{safe_title_yaml}"
date: {v['date']}
video_id: {v['id']}
url: {v['url']}
series: "{name}"
tags: [{tags}]
---

[Home](../../) | [All {name} videos](./)

# {v['title']}

**Series:** {name} &nbsp; **Published:** {v['date']}

[![Video thumbnail](https://img.youtube.com/vi/{v['id']}/hqdefault.jpg)]({v['url']})

[Watch on YouTube]({v['url']})

## Description

{desc}

"""
        if chapters:
            md += f"## Chapters\n\n{chapters}\n"
        md += f"## Transcript\n\n{v['transcript']}\n\n---\n\n"

        nav = ""
        if i > 0:
            p = items[i - 1]
            nav += f"- Previous: [{esc(p['title'])}]({p['file']})\n"
        if i < len(items) - 1:
            n = items[i + 1]
            nav += f"- Next: [{esc(n['title'])}]({n['file']})\n"
        if nav:
            md += f"## More in {name}\n\n{nav}"

        with open(f"videos/{folder}/{v['file']}", "w", encoding="utf-8") as f:
            f.write(md)

    # Index page for this series (shown when you open the folder on GitHub)
    with open(f"videos/{folder}/README.md", "w", encoding="utf-8") as f:
        f.write(f"# {name}\n\n[Back to home](../../)\n\n")
        f.write(f"{len(items)} videos in this series.\n\n")
        f.write("| Date | Video | Watch |\n| --- | --- | --- |\n")
        for v in items:
            f.write(f"| {v['date']} | [{esc(v['title'])}]({v['file']}) "
                    f"| [YouTube]({v['url']}) |\n")

# ---- Home page (README.md) ----
ordered = [n for n in ORDER if n in groups] + [n for n in groups if n not in ORDER]

with open("README.md", "w", encoding="utf-8") as f:
    f.write("# Learn All Things Cyber with T\n\n")
    f.write(f"Notes, descriptions and transcripts for all {len(videos)} videos "
            "on the channel, grouped by topic.\n\n")

    f.write("## Topics\n\n")
    for name in ordered:
        anchor = name.lower().replace(" ", "-")
        f.write(f"- [{name}](#{anchor}) ({len(groups[name])})\n")
    f.write("\n")

    for name in ordered:
        folder = slugify(name)
        f.write(f"## {name}\n\n")
        f.write(f"[Open the {name} folder](videos/{folder}/)\n\n")
        f.write("| Date | Video | Watch |\n")
        f.write("| --- | --- | --- |\n")
        for v in groups[name]:
            f.write(f"| {v['date']} | [{esc(v['title'])}](videos/{folder}/{v['file']}) "
                    f"| [YouTube]({v['url']}) |\n")
        f.write("\n")

print(f"Done: {len(videos)} videos in {len(groups)} series.")
for name in ordered:
    print(f"  {name}: {len(groups[name])}")