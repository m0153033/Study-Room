# Study Room

A free group quiz site for PN III. Pick **Exam 1, 2, 3, 4, 5** or the **Final**. No accounts needed.

- **Host a group:** open the site, tap *Host a group*, pick the exam and share the one-word room password.
- **Join a group:** open the site, tap *Join a group*, and type the password.
- **Final:** one question per concept from every exam you pick, so every topic is covered once.
- **Study on my own:** `ready.html`. Pick exams or single lectures and a session length (10, 25, 50 or no limit). Rate your confidence before each answer; a concept is mastered after two sure-and-right ("Know it") answers on different questions, spaced apart, or three right "Think so" answers. Mastered concepts never come back in the queue. After each session: score, what you mastered, new danger-zone concepts, every question you did, and *Practice what I missed*. Each lecture lists every question you've answered (right or missed last time) with the answer and rationale. Built by `python3 src/build_ready.py` from `src/ready_body.html`.
- **Practice exam:** `exam.html`, the second tab of Study on my own (Study | Practice exam). A mock exam built like the real one: Exams 4 and 5 follow their blueprint (questions and select-all per lecture), others get 50 questions spread by concepts (Final: 100), with a half-length option. Optional timer (1, 1.5 or 2 min per question; it keeps running if you leave and submits itself at zero), flag questions, a question grid, and no answers until you submit. Results: score, time, lectures weakest first, every question with answer and rationale, *Practice what I missed* (opens Study on my own), and a history of past attempts. Answered questions count toward readiness (a flagged right answer counts as a guess; blanks don't count). Built by `python3 src/build_ready.py` from `src/exam_body.html`.
- **NGN-style questions:** optional NCLEX-RN formats (case studies, matrix, drop-down, ordering, highlight, bowtie) in `src/ngn/<topic>.py`, written to the rules in `src/ngn/NGN.md` and built into a separate `NGN` list in questions.js, so group rooms and the classic bank never change. `ngn.js` draws, answers and scores them. Study on my own has an Off / Mix them in / NGN only switch and *Do a full case study*; the Practice exam has an Off / On switch (one whole case study plus a few standalone items, each replacing a regular question from the same lecture). Written so far for Exam 5.
- **Readiness everywhere:** `progress.js` holds the one progress record per device. Study on my own, group rooms (a right answer counts like "Think so") and the home screen's *Your readiness* card all use it. Progress stays on the device (QR code, link or backup code to move it).
- **Med Pass:** `medpass.html`, learn, sort and test the medications, separated by exam. A drug taught in more than one lecture or exam is one card with one set of questions.

Phones connect directly to the host's screen, so the host keeps their tab open while the group plays.
If someone can't connect on school or hospital Wi-Fi, switching to phone data usually fixes it.

## Sign in, sync, study log and question reports (Google Sheet)
Signing in is required: every page (home, Study, Practice exam, Med Pass) sends a signed-out device to the sign-in screen first (`src/signin_guard.html`), then back. A new name creates an account. Only `index.html#admin` skips it. The home page has Signed in as … / Sync now / Sign out, or a Sign in button.

`src/apps_script/Code.gs` runs as a Google Apps Script web app on Mindy's Google Sheet. Its address goes in `SYNC_URL` in `sync.js`.
Sheet tabs: **Who's studying** (name, times studied, questions answered, last studied, studying now), **Question reports**, **Sync** (type `reset` in someone's "PIN reset" cell; they choose a new PIN themselves at their next sign-in), Sessions and Rooms. It saves each person's progress under their name + PIN (PIN stored as a hash; 8 wrong PINs lock that name for 15 minutes), keeps the study log and open rooms for the admin page (`index.html#admin`, password set in Code.gs), and collects "Report a problem with this question" reports (Flags tab; type anything in "done?" to clear one). With `SYNC_URL` empty, all of this is hidden.

## Exam dates
Set `date` (YYYY-MM-DD) for each exam and `FINAL_DATE` in `src/gen_questions.py`, then rebuild. The site shows a countdown next to each exam with a date, and a banner for the next one.

## Updating questions
Exam 1 and Exam 4 questions are written per lecture in `src/*_bank.py`; Exams 2 and 3 live in `src/imported/`.
Run `python3 src/gen_questions.py` to rebuild `questions.js`. Exam 5 lectures get their own `src/ex5*_bank.py` files.

## Updating Med Pass
Per-exam drug data lives in `src/medpass/` (`mp1_data.py`, `mp2.json` + `mp2_extra.py`, `mp3.json`, `mp4.json`). `merge.py` combines them; `build_mp.py` builds `medpass.html`.
