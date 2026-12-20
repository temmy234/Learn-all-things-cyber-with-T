import json, re, glob, os
from datetime import datetime

def clean_vtt(path):
    """Turn a .vtt file into plain paragraphs without timestamps or duplicates."""
    lines, last = [], ""
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if (not line or line.startswith(("WEBVTT", "Kind:", "Language:"))
                    or "-->" in line or line.isdigit()):
                continue
            line = re.sub(r"<[^>]+>", "", line)  # remove inline tags
            if line and line != last:
                lines.append(line)
                last = line
    text = " ".join(lines)
    # break into rough paragraphs every ~5 sentences
    sentences = re.split(r"(?<=[.!?])\s+", text)
    paras = [" ".join(sentences[i:i+5]) for i in range(0, len(sentences), 5)]
    return "\n\n".join(paras)

def slugify(s):
    s = re.sub(r"[^\w\s-]", "", s.lower())
    return re.sub(r"[\s_-]+", "-", s).strip("-")[:60]

os.makedirs("videos", exist_ok=True)
index = []

for info_path in sorted(glob.glob("raw/*.info.json")):
    with open(info_path, encoding="utf-8") as f:
        d = json.load(f)

        # Skip files that are not real videos (channel/playlist metadata)
    if d.get("_type") in ("playlist", "multi_video") or not d.get("upload_date"):
        print("Skipping:", info_path)
        continue

    vid = d["id"]
    title = d["title"]
    date = datetime.strptime(d["upload_date"], "%Y%m%d").strftime("%Y-%m-%d")
    url = f"https://www.youtube.com/watch?v={vid}"

    vtt = glob.glob(f"raw/{vid}.*.vtt")
    txt = f"raw/{vid}.txt"  # Whisper output, if any
    if vtt:
        transcript = clean_vtt(vtt[0])
    elif os.path.exists(txt):
        transcript = open(txt, encoding="utf-8").read()
    else:
        transcript = "_No transcript available._"

    chapters = ""
    for c in d.get("chapters") or []:
        t = int(c["start_time"])
        stamp = f"{t//3600:02d}:{(t%3600)//60:02d}:{t%60:02d}"
        chapters += f"- [{stamp}]({url}&t={t}s) {c['title']}\n"

    tags = ", ".join(d.get("tags") or [])
    md = f"""---
title: "{title.replace('"', "'")}"
date: {date}
video_id: {vid}
url: {url}
tags: [{tags}]
---

# {title}

[Watch on YouTube]({url})

## Description

{d.get('description', '')}

"""
    if chapters:
        md += f"## Chapters\n\n{chapters}\n"
    md += f"## Transcript\n\n{transcript}\n"

    fname = f"videos/{date}-{slugify(title)}.md"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(md)
    index.append((date, title, fname))

# Build the README index
index.sort(reverse=True)
with open("README.md", "w", encoding="utf-8") as f:
    f.write("# My YouTube Channel Archive\n\n")
    f.write(f"{len(index)} videos, with descriptions and transcripts.\n\n")
        for date, title, fname in index:
        safe_title = title.replace("|", "\\|")
        f.write(f"- {date}: [{safe_title}]({fname})\n")

print(f"Done: {len(index)} videos converted.")