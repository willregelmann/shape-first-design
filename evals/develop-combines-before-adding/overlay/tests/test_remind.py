from datetime import date

from src.chores import Chore
from src.remind import Reminders


def test_whoever_has_the_turn_is_reminded_exactly_once_for_that_time():
    got = []
    r = Reminders(send=lambda who, msg: got.append(who) or True)
    chores = [Chore("bins", ["ana", "ben"], 7, date(2026, 1, 5))]
    r.run(chores, date(2026, 1, 5))
    r.run(chores, date(2026, 1, 6))
    assert got == ["ana"]


def test_a_reminder_that_cant_be_delivered_says_so_and_is_tried_again():
    tries = []
    r = Reminders(send=lambda who, msg: tries.append(who) and False)
    chores = [Chore("bins", ["ana"], 7, date(2026, 1, 5))]
    assert r.run(chores, date(2026, 1, 5)) == ["couldn't remind ana about bins"]
    r.run(chores, date(2026, 1, 6))
    assert tries == ["ana", "ana"]
