# Day 10: AI drafts, you verify

What I built:I built a Python script (ai_report.py) that generates an AI-based SOC incident summary using security log data. The script identifies large data uploads from company hosts to external IP addresses and creates an incident report. It also verifies whether the generated report contains accurate information from the original evidence.

What it printed:Generated an incident summary showing 5 large uploads (2.9 MB) from host "web-01" to external IP 203.0.113.235. The report verification found 0 incorrect items and successfully caught the fake IP 10.9.9.9.

What I learned:I learned how AI can generate SOC incident reports using security log data. I also understood how to verify AI-generated reports by checking IP addresses and timestamps against the original evidence. This helps prevent incorrect information from being included in security incident reports.

![output](output_day10.png)

> How: open Day 10 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day10.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- AI writes the summary fast; your code checks every address and time
- A trap test proves the checker works
- Keys in the environment, never in the code

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-soc` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-soc.git` (first time only), then `%cd cbc-internship-ai-soc` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-10` (it is fine if it is already there).
3. Make the file `day-10/ai_report.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-10/ai_report.py`. Colab: start a new cell with the line `%%writefile day-10/ai_report.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-10/ai_report.py`. Colab: `!python day-10/ai_report.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day10.png`.
6. Make day-10/ai_report.py and run it (with no key the offline stub writes the draft).
7. Optional: set LLM_API_URL, LLM_API_KEY and LLM_MODEL for any OpenAI-compatible API and run again.
8. Finish `day-10/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day10.png` and add the line `![output](output_day10.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 10: AI drafts, you verify"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai-soc/tree/main/day-10 and check your files are there. Copy that address, paste it in the Day 10 box below and press Send. Day 11 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-soc` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Let AI draft the your practice shop incident summary and catch a made-up address.

## Run
```
python day-10/ai_report.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
