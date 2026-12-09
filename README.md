# Study Room

A free group quiz site for PN III. Pick **Exam 1, 2, 3, 4, 5** or the **Final**. No accounts needed.

- **Host a group:** open the site, tap *Host a group*, pick the exam and share the one-word room password.
- **Join a group:** open the site, tap *Join a group*, and type the password.
- **Final:** one question per concept from every exam you pick, so every topic is covered once.
- **Study on my own:** `ready.html`. Pick exams or single lectures and a session length (10, 25, 50 or no limit). Rate your confidence before each answer; a concept is mastered after two sure-and-right ("Know it") answers on different questions, spaced apart, or three right "Think so" answers. Mastered concepts never come back in the queue. After each session: score, what you mastered, new danger-zone concepts, every question you did, and *Practice what I missed*. Each lecture lists every question you've answered (right or missed last time) with the answer and rationale. Built by `python3 src/build_ready.py` from `src/ready_body.html`.
- **Readiness everywhere:** `progress.js` holds the one progress record per device. Study on my own, group rooms (a right answer counts like "Think so") and the home screen's *Your readiness* card all use it. Progress stays on the device (QR code, link or backup code to move it).
- **Med Pass:** `medpass.html`, learn, sort and test the medications, separated by exam. A drug taught in more than one lecture or exam is one card with one set of questions.

Phones connect directly to the host's screen, so the host keeps their tab open while the group plays.
If someone can't connect on school or hospital Wi-Fi, switching to phone data usually fixes it.

## Updating questions
Exam 1 and Exam 4 questions are written per lecture in `src/*_bank.py`; Exams 2 and 3 live in `src/imported/`.
Run `python3 src/gen_questions.py` to rebuild `questions.js`. Exam 5 lectures get their own `src/ex5*_bank.py` files.

## Updating Med Pass
Per-exam drug data lives in `src/medpass/` (`mp1_data.py`, `mp2.json` + `mp2_extra.py`, `mp3.json`, `mp4.json`). `merge.py` combines them; `build_mp.py` builds `medpass.html`.
