"""Build a peer-teaching script with hook, walkthrough, check questions and recap."""
def build_script(topic,key_points,minutes=10):
    sections=[("Hook (1 min)",f"Ask: where have you seen {topic} in daily life?"),
              ("Core idea (3 min)",f"Explain simply: {key_points[0]}"),
              ("Walkthrough (3 min)","; ".join(key_points[1:]) or "Work one example slowly."),
              ("Check (2 min)","Ask your partner to predict the next step before you show it."),
              ("Recap (1 min)",f"Partner summarises {topic} in one sentence; correct gently.")]
    checks=[f"Can you give your own example of {topic}?",
            "Which step felt confusing?","How is this different from what you expected?"]
    return {"topic":topic,"minutes":minutes,"sections":sections,"check_questions":checks}
def main():
    s=build_script("Ohm's law",["Voltage pushes current through resistance",
                   "V = I x R","Double resistance halves current at same voltage"],minutes=10)
    print(f"Peer-teaching script: {s['topic']} ({s['minutes']} min)")
    for title,body in s["sections"]: print(f"\n[{title}] {body}")
    print("\nCheck questions:")
    for q in s["check_questions"]: print(" -",q)
if __name__=="__main__": main()
