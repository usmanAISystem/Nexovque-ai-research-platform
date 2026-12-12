from planner import get_plan

def test_planner_works():
    result = get_plan("AI in education")
    assert result is not None
    print("Test 1 Passed: Planner returned a response ")
