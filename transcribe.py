import glob, json, os, subprocess, sys
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
os.makedirs("audio", exist_ok=True)

PROMPT = ("Cybersecurity lesson. Terms: CIA triad, Splunk, Nmap, Wireshark, "
          "Metasploit, OWASP Top 10, TryHackMe, Kali Linux, CIDR, subnetting, "
          "IPv4, cryptography, incident response, SIEM.")

for info in sorted(glob.glob("raw/*.info.json")):
    with open(info, encoding="utf-8") as f:
        d = json.load(f)
    if not d.get("upload_date"):
        continue
    vid = d["id"]
    out = f"raw/{vid}.txt"
    if os.path.exists(out):
        continue  # already done, so you can stop and resume

    print("Working on:", d["title"])
    subprocess.run([sys.executable, "-m", "yt_dlp",
                    "--js-runtimes", "node",
                    "--remote-components", "ejs:github",
                    "-f", "bestaudio",
                    "-o", f"audio/{vid}.%(ext)s",
                    f"https://www.youtube.com/watch?v={vid}"])
    files = glob.glob(f"audio/{vid}.*")
    if not files:
        print("DOWNLOAD FAILED for:", d["title"])
        continue
    audio = files[0]

    segments, _ = model.transcribe(audio, language="en", vad_filter=True,
                                   beam_size=5, initial_prompt=PROMPT)

    paras, cur, count, prev_end = [], [], 0, None
    for s in segments:
        text = s.text.strip()
        gap = (s.start - prev_end) if prev_end is not None else 0
        ends_sentence = bool(cur) and cur[-1].endswith((".", "?", "!"))
        if cur and ((gap > 1.5 and count > 40) or (count > 90 and ends_sentence)):
            paras.append(" ".join(cur))
            cur, count = [], 0
        cur.append(text)
        count += len(text.split())
        prev_end = s.end
    if cur:
        paras.append(" ".join(cur))

    with open(out, "w", encoding="utf-8") as f:
        f.write("\n\n".join(paras))
    os.remove(audio)

print("All done.")