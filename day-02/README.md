# Day 2: Triage: what first?

What I built: I built a Python-based SOC alert triage script (triage.py) that scores each security alert using its severity, host value, and blocklist status, then ranks the top 5 alerts to investigate first while separating low-score noise.

What it printed: It printed the top 5 highest-scoring alerts (with each alert's score, timestamp, rule, host, and source IP) followed by a summary showing the top alert, its score, and how many total alerts were counted as low-score noise (score <= 4).

What I learned: I learned how SOC analysts prioritize alerts using a risk-based scoring formula instead of checking them one by one, so critical threats on high-value hosts get attention first. For a false positive, I would close a low-severity alert on a low-value host from a non-blocklisted IP (such as [replace with a low-score alert rule from your set]), because its low score indicates routine background noise rather than an active threat.

![output](output_day2.png)

> How: open Day 2 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day2.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Score = severity x how valuable the host is
- A blocklist match adds to the score
- Work the top first; low-score noise goes last

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-soc` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-soc.git` (first time only), then `%cd cbc-internship-ai-soc` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-02` (it is fine if it is already there).
3. Make the file `day-02/triage.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-02/triage.py`. Colab: start a new cell with the line `%%writefile day-02/triage.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-02/triage.py`. Colab: `!python day-02/triage.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day2.png`.
6. Write in README: which low alert would you close as a false positive, and why?
7. Finish `day-02/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day2.png` and add the line `![output](output_day2.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 2: Triage: what first?"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-soc/tree/main/day-02 and check your files are there. Copy that address, paste it in the Day 2 box below and press Send. Day 3 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-soc` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Score every alert of your practice shop and list the top 5 to look at first.

## Run
```
python day-02/triage.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
