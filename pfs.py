def compute_pfs(income, expenses, savings, debt, investments, emergency_fund):
    income_expense_score = min(income / (expenses + 1), 1)
    savings_score = min(savings / income, 1)
    debt_score = 1 - min(debt / income, 1)
    investment_score = min(investments / 12, 1)
    emergency_score = 1 if emergency_fund >= 6 * expenses else 0.5

    score = (
        income_expense_score * 0.30 +
        savings_score * 0.20 +
        debt_score * 0.20 +
        investment_score * 0.15 +
        emergency_score * 0.15
    ) * 100

    return round(score, 2)
