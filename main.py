"""Most convincing fake standup update, one line.

Scored on standup grammar (yesterday/today/blockers), plausible
specificity (a ticket, a metric, a named system), and the one
detail nobody would invent.
"""

CANDIDATES = [
    "Yesterday I shipped the retry logic for the payments webhook, today I'm watching the error rate before I touch the queue, no blockers — just waiting on one review from Priya.",
    "Yesterday: migrated the last two cron jobs off the legacy scheduler. Today: load-testing the new one at 3x traffic. Blocker: staging DB is still a snapshot from Tuesday.",
    "Quick update: the flaky checkout test is green 40 runs in a row after I pinned the timezone, today I'm deleting the workaround flag, no blockers.",
    "Yesterday I paired with Marco on the search ranking tweak, click-through is up 2% on the canary, today we decide whether to roll to 50%, blocker is just the experiment review at 2pm.",
    "Yesterday: closed the memory leak in the image worker, it was the thumbnail cache never expiring. Today: backfilling the jobs that timed out. No blockers.",
    "Yesterday I got the new onboarding flow behind a flag for internal users, today I'm fixing the one tooltip that points at nothing, blocker: design owes me the empty-state copy.",
    "Update: API p95 is down from 840ms to 310ms after the index change, today I'm doing the same pass on the reports endpoint, no blockers.",
    "Yesterday: reproduced the double-charge bug in staging, it only fires when the retry crosses midnight UTC. Today: patch plus a regression test. Blocker: none, unless finance wants a postmortem first.",
    "Yesterday I untangled the feature-flag mess in billing, three dead flags removed, today I'm writing the runbook so the next person does not re-add them, no blockers.",
    "Yesterday: the mobile crash rate dropped after the 4.2.1 hotfix, today I'm triaging the last two ANRs, blocker is a device lab slot at noon.",
    "Yesterday I shadowed support for an hour and found why refunds confuse people, today I'm renaming the two buttons that cause it, no blockers.",
    "Yesterday the data pipeline caught up at 6am after the vendor file landed late, today I'm adding the alert so we hear about it before standup does, no blockers.",
]

GRAMMAR = ("yesterday", "today", "blocker")
SPECIFIC = ("%", "ms", "utc", "staging", "canary", "flag", "p95", "cron",
            "webhook", "queue", "cache", "index", "hotfix", "pipeline")


def score(line):
    low = line.lower()
    points = 4 * sum(w in low for w in GRAMMAR)
    points += 2 * sum(w in low for w in SPECIFIC)
    points += 3 if any(ch.isdigit() for ch in line) else 0
    points += 2 if "no blockers" in low or "blocker" in low else 0
    words = len(line.split())
    points -= abs(words - 34) // 8
    return points


def best():
    return max(CANDIDATES, key=score)


if __name__ == "__main__":
    print(best())
