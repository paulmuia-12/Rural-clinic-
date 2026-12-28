"""Diesel generator vs solar for a rural clinic in Isiolo."""
import matplotlib.pyplot as plt
def read_params(filename):
    """Read parameters.txt (name = value per line) into a dictionary and reject impossible values."""
    p = {}
    with open(filename) as f:
        for line in f:
            name, value = line.split("=")
            p[name.strip()] = float(value)
            if p[name.strip()] <= 0:
                raise ValueError(name.strip() + " must be greater than 0")
    return p
def generator_yearly(p, change=0):
    """Generator cost per year (Ksh) = fuel cost + maintenance."""
    litres = p["daily_load"] * p["fuel_use"] * 365
    return litres * p["diesel_price"] * (1 + change) + p["gen_maintenance"]
def cumulative(p):
    """Return cumulative cost lists (generator, solar) for each year."""
    years = range(1, int(p["years"]) + 1)
    gen = [generator_yearly(p) * y for y in years]
    solar = [p["solar_capital"] + p["solar_maintenance"] * y for y in years]
    return gen, solar
def payback(p, change=0):
    """Payback (years) = solar capital / yearly saving."""
    return p["solar_capital"] / (generator_yearly(p, change) - p["solar_maintenance"])
def save_results(p, gen, solar):
    """Write the yearly table and the sensitivity results to results.txt."""
    with open("results.txt", "w") as f:
        f.write("Year  Generator cumulative (Ksh)  Solar cumulative (Ksh)\n")
        for i in range(len(gen)):
            f.write(f"{i + 1:<6}{gen[i]:<28,.0f}{solar[i]:,.0f}\n")
        for c in (-0.2, 0, 0.2):
            f.write(f"Payback at diesel {c:+.0%}: {payback(p, c):.2f} years\n")
def run_tests(p):
    """Six tests: normal, boundary and invalid. Tests 1 and 2 are hand-checked."""
    gen, solar = cumulative(p)
    assert round(generator_yearly(p)) == 548896      # by hand: 444,896 + 104,000
    assert round(payback(p), 2) == 1.86              # by hand: 1,000,000 / 538,896
    assert solar[0] == 1010000                       # boundary: year 1
    assert solar[-1] == 1100000                      # boundary: year 10
    assert payback(p, 0.2) < payback(p, -0.2)        # dearer diesel pays back sooner
    with open("bad.txt", "w") as f:                  # invalid: negative diesel price
        f.write("diesel_price = -5\n")
    try:
        read_params("bad.txt")
        assert False
    except ValueError:
        print("All 6 tests passed")
def main():
    """Read data, calculate, save results, run tests and plot."""
    try:
        p = read_params("parameters.txt")
    except (OSError, ValueError, KeyError) as error:
        print("Input error:", error)
        return
    gen, solar = cumulative(p)
    save_results(p, gen, solar)
    for c in (-0.2, 0, 0.2):
        print("Diesel", format(c, "+.0%"), "payback:", round(payback(p, c), 2), "years")
    run_tests(p)
    years = range(1, len(gen) + 1)
    plt.plot(years, gen, label="Diesel generator")
    plt.plot(years, solar, label="Solar system")
    plt.xlabel("Year"); plt.ylabel("Cumulative cost (Ksh)")
    plt.title("Cumulative cost over 10 years"); plt.legend(); plt.grid(True)
    plt.savefig("plot.png"); plt.show()
main()
