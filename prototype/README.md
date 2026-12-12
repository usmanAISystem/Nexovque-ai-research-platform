# Prototype - Day 3+4 - Planner Agent

## Kya karta hai?
User ka sawal lega -> Planner Agent usko 4-5 sub-tasks me tor dega.

## Kaise chalaye?
python prototype/planner.py

## Example
Input: What is AI in healthcare?
Output:
1. AI ki definition...
2. Use cases...
3. Comparison...
4. Verify...
5. Summary...

## Next
Day 5-7: RAG Q&A Prototype isi folder me add hoga.

---

**How to Run**
- Fix Version (Day 4):
1. pip install -r requirements.txt
2. Add your GEMINI_API_KEY in .env file
3. Run: uvicorn prototype.main:app --reload
4. Open /planner/test in browser and send a question
