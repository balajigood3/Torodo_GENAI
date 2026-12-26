# Task 5: Grounded Q&A Assistant with Citations — Report

Complete this report only after running the notebook on the official notice files.

1. I reviewed the assistant rules and all 10 notices, and classified each notice using its status and effective dates.
2. The validity filter excluded notices that were withdrawn, drafts, plans, not yet active, expired, or replaced.
3. The TF-IDF system used only notices valid on **[date]**.
4. I selected a refusal threshold of **[value]**, based on the two unanswerable questions and the answerable practice questions.
5. Across the 10 passenger questions, **[x]** answers were correct, **[y]** cited the wrong notice, and **[z]** correctly returned “I do not know”.
6. The main retrieval error was **[describe]**.
7. The main answer-generation or sentence-selection error was **[describe]**.
8. The language-model comparison on three questions showed **[describe actual result]**.
9. A computer finds notices more reliably when each notice has a unique number, clear title, explicit status, unambiguous start and end dates, and one policy per paragraph.
10. The assistant should refuse whenever the evidence is weak or the notices do not state the requested fact.

Replace every bracketed field with measured results. Do not report unrun experiments as completed.
