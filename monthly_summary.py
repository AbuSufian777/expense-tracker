def clean_expenses(expenses):
    if not isinstance(expenses, list):
        raise TypeError("expenses must be a list")
    cleaned = []
    for item in expenses:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError("each expense must be a (category, amount) pair")
        category, amount = item
        if not isinstance(category, str) or not category.strip():
            raise ValueError("category must be a non-empty string")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number")
        if amount < 0:
            raise ValueError("amount cannot be negative")
        cleaned.append((category.strip().title(), float(amount)))
    return cleaned


def monthly_summary(expenses):
    cleaned = clean_expenses(expenses)
    totals = {}
    for category, amount in cleaned:
        totals[category] = totals.get(category, 0.0) + amount
    grand_total = sum(totals.values())
    sorted_totals = dict(sorted(totals.items(), key=lambda pair: pair[1], reverse=True))
    top_category = next(iter(sorted_totals), None)
    top_amount = sorted_totals[top_category] if top_category else 0.0
    shares = {}
    for category, amount in sorted_totals.items():
        shares[category] = round((amount / grand_total * 100) if grand_total else 0.0, 2)
    return {
        "category_totals": sorted_totals,
        "grand_total": round(grand_total, 2),
        "top_category": top_category,
        "top_amount": round(top_amount, 2),
        "category_share_percent": shares,
        "expense_count": len(cleaned),
    }


def format_summary(summary):
    if summary["expense_count"] == 0:
        return "No expenses recorded for this month."
    lines = ["Monthly Expense Summary", "-----------------------"]
    for category, amount in summary["category_totals"].items():
        share = summary["category_share_percent"][category]
        lines.append(f"{category}: {amount:.2f} ({share:.2f}%)")
    lines.append(f"Total: {summary['grand_total']:.2f}")
    lines.append(f"Top category: {summary['top_category']} ({summary['top_amount']:.2f})")
    return "\n".join(lines)


def main():
    sample_expenses = [
        ("food", 450),
        ("transport", 120),
        ("Food", 300),
        ("books", 650),
        ("transport", 80),
    ]
    summary = monthly_summary(sample_expenses)
    print(format_summary(summary))


if __name__ == "__main__":
    main()
