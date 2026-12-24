from monthly_summary import monthly_summary, format_summary


def test_totals_and_top_category():
    result = monthly_summary([("food", 450), ("transport", 120), ("Food", 300), ("books", 650)])
    assert result["category_totals"] == {"Food": 750.0, "Books": 650.0, "Transport": 120.0}
    assert result["grand_total"] == 1520.0
    assert result["top_category"] == "Food"
    assert result["top_amount"] == 750.0
    assert result["expense_count"] == 4


def test_empty():
    result = monthly_summary([])
    assert result["grand_total"] == 0.0
    assert result["top_category"] is None
    assert format_summary(result) == "No expenses recorded for this month."


def test_invalid_input():
    bad_inputs = ["not-a-list", [("food", -5)], [("", 10)], [("food", "ten")], [("food", True)], [("food",)]]
    for bad in bad_inputs:
        try:
            monthly_summary(bad)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError(f"expected error for {bad!r}")


if __name__ == "__main__":
    test_totals_and_top_category()
    test_empty()
    test_invalid_input()
    print("All monthly_summary tests passed.")
