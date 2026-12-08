"""
Compound Interest Calculator — Future value with yearly growth table.
Stdlib only. Run: python3 compound_interest_calculator.py [--interactive]
"""
import argparse

def future_value(principal, rate_pct, years, compounds_per_year=12):
    r = rate_pct / 100
    n = compounds_per_year
    return principal * (1 + r / n) ** (n * years)

def yearly_table(principal, rate_pct, years, compounds_per_year=12):
    rows = []
    for y in range(1, years + 1):
        rows.append((y, future_value(principal, rate_pct, y, compounds_per_year)))
    return rows

def demo():
    p, r, y = 100000, 8, 10
    fv = future_value(p, r, y)
    print("=== Compound Interest Calculator ===")
    print(f"Principal: Rs {p:,.2f} | Rate: {r}% p.a. | Years: {y} | Compounded monthly")
    print(f"Future Value: Rs {fv:,.2f}")
    print(f"Interest Earned: Rs {fv - p:,.2f}")
    print("\nYear-wise growth:")
    for year, val in yearly_table(p, r, y):
        print(f"  Year {year:>2}: Rs {val:>12,.2f}")
    # Compare simple interest
    si = p * (1 + r/100 * y)
    print(f"\nSimple interest would give only Rs {si:,.2f} — compounding adds Rs {fv-si:,.2f}.")

def interactive():
    p = float(input("Principal (Rs): "))
    r = float(input("Annual interest rate (%): "))
    y = int(input("Years: "))
    n = int(input("Compounds per year (12=monthly, 1=yearly) [12]: ") or 12)
    fv = future_value(p, r, y, n)
    print(f"\nFuture Value: Rs {fv:,.2f} | Interest: Rs {fv-p:,.2f}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--interactive", action="store_true"); a = ap.parse_args()
    interactive() if a.interactive else demo()
