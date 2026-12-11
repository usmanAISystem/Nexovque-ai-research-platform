# Nexovque - Day 3+4 - Planner Agent Prototype
# Kaam: User ka bara sawal -> 4-5 chote sub-tasks me torna

def planner_agent(question: str):
    q = question.lower()

    if "ai" in q or "artificial" in q:
        tasks = [
            "1. AI ki definition aur types ko research karo",
            "2. AI ke real-world use cases dhoondo with sources",
            "3. AI ke faide aur nuksaan ka comparison karo",
            "4. Latest 2026 ke AI trends verify karo",
            "5. Final findings ko summary me likho"
        ]
    elif "business" in q or "startup" in q:
        tasks = [
            "1. Market size aur competitors research karo",
            "2. Target customers ki list banao",
            "3. Business model ka comparison karo",
            "4. Risks aur opportunities verify karo",
            "5. Final recommendation report banao"
        ]
    else:
        tasks = [
            f"1. Topic ko samjho: {question}",
            "2. Is topic pe 3-4 authentic sources dhoondo",
            "3. Main points ka comparison karo",
            "4. Facts ko verify karo with citations",
            "5. Final verified summary banao"
        ]
    return tasks

if __name__ == "__main__":
    q = input("Apna research question likho: ")
    print("\n--- Planner Agent Output ---")
    for t in planner_agent(q):
        print(t)
