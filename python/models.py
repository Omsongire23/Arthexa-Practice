def ticket_summary(ticket):
    return (f"{ticket['passenger']}: {ticket['from']} to {ticket['to']} "
            f"on {ticket['date']}, seat {ticket['seat']}")


def run_rate(runs, overs):
    # Decimal overs; for cricket's overs.ball notation use helper below.
    if overs <= 0 or runs < 0:
        raise ValueError("Invalid innings")
    return runs / overs


def cricket_run_rate(runs, notation):
    whole, _, ball = str(notation).partition(".")
    balls = int(ball or "0")
    overs = int(whole)
    if not 0 <= balls <= 5 or overs < 0:
        raise ValueError("Invalid cricket overs")
    return run_rate(runs, (6 * overs + balls) / 6)


if __name__ == "__main__":
    ticket = {"passenger": "Om", "from": "Nashik", "to": "Mumbai", "date": "2027-01-05", "seat": 14}
    innings = {"team": "India", "runs": 75, "wickets": 2, "overs": "12.3"}
    print(ticket_summary(ticket))
    print(f"Run rate: {cricket_run_rate(innings['runs'], innings['overs']):.2f}")
