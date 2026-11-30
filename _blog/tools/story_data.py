"""The sample-week data from the SeaScape boards (Home-Merged and SeaScape), ported from their scripts."""
OK, BAD = "#2f6b5a", "#c8321a"
D = [
    {"tab": "EXECUTIVE", "role": "EXECUTIVE", "init": "CIO", "name": "The CIO",
     "q1": "“Treasury is aligned. Lending is running on two rate sheets.”",
     "q2": "“AI is doing more in payments, less in pricing, and the bill is down 21%.”",
     "aiTitle": "AI ACROSS THE COMPANY", "aiScope": "This week, against last",
     "aiStats": [{"label": "CONTRIBUTION", "value": "31% of answers", "bar": "31%", "color": "#151821", "note": "drafted by AI · ▲ 6 pts"},
                 {"label": "EXPANDING", "value": "▲ Payments", "bar": "72%", "color": OK, "note": "Treasury ▲ · Lending pricing ▼"},
                 {"label": "EFFICIENCY", "value": "▼ 38%", "bar": "62%", "color": OK, "note": "time to a trusted answer"}],
     "aiWatch": [{"tag": "LOW CONFIDENCE", "color": BAD, "text": "Lending pricing: two rate sheets, so AI answers are held back"},
                 {"tag": "DRIFT", "color": "#8a6d33", "text": "HR leave answers are drifting from Policy v2"}]},
    {"tab": "MANAGER", "role": "MANAGER", "init": "DK", "name": "Dan K., Head of Treasury",
     "q1": "“I can see Maya is carrying wire limits and FX.”",
     "q2": "“Let me move FX cut-off to Sam.”",
     "aiTitle": "AI IN TREASURY", "aiScope": "This week, against last",
     "aiStats": [{"label": "CONTRIBUTION", "value": "46% of checks", "bar": "46%", "color": "#151821", "note": "new-payee checks drafted by the payments agent"},
                 {"label": "EXPANDING", "value": "▲ New-payee checks", "bar": "60%", "color": OK, "note": "new for AI this week"},
                 {"label": "EFFICIENCY", "value": "▼ 30%", "bar": "70%", "color": OK, "note": "review time per check"}],
     "aiWatch": [{"tag": "LOW CONFIDENCE", "color": BAD, "text": "FX cut-off: two memos in use, AI holds back"},
                 {"tag": "DRIFT", "color": "#8a6d33", "text": "Cash forecast answers are drifting from the current model"}]},
    {"tab": "EMPLOYEE", "role": "EMPLOYEE", "init": "MR", "name": "Maya R., Analyst",
     "q1": "“Wire limits are on track. FX cut-off is at risk.”",
     "q2": "“I fixed one line in the FAQ, and now everyone, people and AI, uses it.”",
     "aiTitle": "AI IN MY WORK", "aiScope": "This week",
     "aiStats": [{"label": "CONTRIBUTION", "value": "34 answers", "bar": "55%", "color": "#151821", "note": "Copilot answered for you, from Policy v4"},
                 {"label": "EXPANDING", "value": "▲ Drafting checks", "bar": "40%", "color": OK, "note": "the payments agent took this on"},
                 {"label": "EFFICIENCY", "value": "≈ 3 hours", "bar": "45%", "color": OK, "note": "saved on wire-limit questions"}],
     "aiWatch": [{"tag": "LOW CONFIDENCE", "color": BAD, "text": "2 answers on FX cut-off were flagged for you to check"}]},
]


def ctx(v):
    s = D[v]
    days = [{"tab": d["tab"], "selected": "true" if i == v else "false",
             "bg": "#ffffff" if i == v else "#fbf8f2", "color": "#151821" if i == v else "#5c5a52",
             "bar": "#264f86" if i == v else "transparent", "pick": None} for i, d in enumerate(D)]
    return {"days": days, "view": {"exec": v == 0, "mgr": v == 1, "emp": v == 2},
            "story": {k: s[k] for k in ("role", "init", "name", "q1", "q2", "aiTitle", "aiScope", "aiStats", "aiWatch")}}
