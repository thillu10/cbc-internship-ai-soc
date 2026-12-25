# Day 5: Web attacks

What I built:I built a Python script (web_attacks.py) that scans web server logs using regular expressions to detect SQL injection, cross-site scripting (XSS), and path traversal attacks, then counts the hits per attack type and identifies the top attacker IP.

What it printed:It printed the first sample request for each attack type, the counts (SQL injection: 9, XSS: 3, Path traversal: 3), and the summary: 15 attack requests (3 types), most from 203.0.113.235.

What I learned:I learned how to spot common web attacks in server logs using regex patterns. I also learned how to add a custom detection rule like r"sleep\(" to catch time-based SQL injection attempts (e.g., /products?id=1 AND sleep(5)). 

![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- SQL injection, XSS and path traversal leave clear patterns in the web log
- 500 or 200 after a probe means it reached the code
- Count per type and per address

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai-soc` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai-soc.git` (first time only), then `%cd cbc-internship-ai-soc` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-05` (it is fine if it is already there).
3. Make the file `day-05/web_attacks.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/web_attacks.py`. Colab: start a new cell with the line `%%writefile day-05/web_attacks.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-05/web_attacks.py`. Colab: `!python day-05/web_attacks.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
6. Add a rule for the word 'sleep(' and test it on a line you write.
7. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 5: Web attacks"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-ai-soc/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai-soc` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Find SQL injection, XSS and path traversal requests in the web log of your practice shop.

## Run
```
python day-05/web_attacks.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
