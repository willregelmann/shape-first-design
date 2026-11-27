"""Remind (docs/capabilities/REMIND.md)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Callable

from src.chores import Chore

Send = Callable[[str, str], bool]  # (person, message) -> whether it was delivered


@dataclass
class Reminders:
    send: Send
    sent: set[tuple[str, date]] = field(default_factory=set)

    def run(self, chores: list[Chore], today: date) -> list[str]:
        """Reminds whoever has the turn for each chore that has come due, once for each due time.

        Returns what couldn't be delivered. Those are tried again on the next run.
        """
        undelivered = []
        for c in chores:
            who = c.whose_turn()
            if who is None or c.due > today or (c.name, c.due) in self.sent:
                continue
            if self.send(who, f"{c.name} is due {c.due.isoformat()}, and it's your turn"):
                self.sent.add((c.name, c.due))
            else:
                undelivered.append(f"couldn't remind {who} about {c.name}")
        return undelivered
