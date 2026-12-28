# Day 8: MITRE ATT&CK

What I built:I built a Python script (attack_map.py) that analyses authentication (auth), web (web), and firewall (fw) logs to identify suspicious activities and map them to MITRE ATT&CK techniques.

What it printed:It detected 3 suspicious security findings, including SQL Injection in web logs, successful access to the /admin page, and 5 large file uploads to an external address. The findings were mapped to MITRE ATT&CK techniques T1190 and T1048.

What I learned:I learned how SOC analysts analyse different log sources to identify potential cyberattacks. I also learned how to use Python conditions and regular expressions to detect suspicious patterns and map security findings to MITRE ATT&CK techniques.

![output](output_day8.png)

> How: open Day 8 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day8.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- ATT&CK = shared names for attacker behaviour
- T1110 brute force, T1078 valid accounts, T1190 public app, T1048 exfiltration
- Write the evidence next to each ID

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-soc` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-soc.git` (first time only), then `%cd cbc-internship-ai-soc` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-08` (it is fine if it is already there).
3. Make the file `day-08/attack_map.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-08/attack_map.py`. Colab: start a new cell with the line `%%writefile day-08/attack_map.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-08/attack_map.py`. Colab: `!python day-08/attack_map.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day8.png`.
6. Look up one of your IDs on attack.mitre.org and add one line about it to README.
7. Finish `day-08/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day8.png` and add the line `![output](output_day8.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 8: MITRE ATT&CK"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-soc/tree/main/day-08 and check your files are there. Copy that address, paste it in the Day 8 box below and press Send. Day 9 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-soc` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Map what you found at your practice shop to MITRE ATT&CK IDs with the evidence.

## Run
```
python day-08/attack_map.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
