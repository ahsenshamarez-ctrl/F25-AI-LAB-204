# Week 7 — Integrated Revision: Campus Helpdesk Assistant

**Student:** Rasikh Ali — 42365  
**Course:** CAI601400 — Artificial Intelligence Lab

This folder contains a beginner-friendly command-line assistant combining keyword rules, basic text tokenization, and BFS route finding.

## Run
From this folder:
```bash
python campus_helpdesk.py
```

No external packages are required. Enter a student question and type `quit` to exit.

## Example queries
- Where can I get help with registration?
- I need help with my tuition fee payment.
- I forgot my portal password.
- What is the best place to relax? (unknown-query fallback)

## Contents
- `campus_helpdesk.py`: text cleaning, keyword classification, campus graph, BFS, and command-line interface.
- `Lab7_Report.md`: PEAS table, environment assumptions, graph and path trace, sample tests, concept mapping, limitations, and reflection.
- `outputs/sample_outputs.txt`: sample runs for three known services and one unknown query.

## Limitations
The graph and service rules are demonstrations. The assistant does not access official university records or policies and must not be treated as authoritative university advice.
