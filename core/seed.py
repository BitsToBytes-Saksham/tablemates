"""The fictional Appendix B roster, recreated independently for every login."""

from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from django.utils import timezone

from core import policy
from core.models import Block, Event, Member, Report, SeatRequest

PERSONAS = {"priya": "Priya", "arjun": "Arjun", "vikram": "Vikram", "moderator": "Moderator"}
# key, gender, seeks, age, accepted minimum/maximum, wait at E1 seating, profile line
ROSTER = [
    ("priya", "W", "M", 26, 25, 31, 0, "Weekend trekker. Will judge your filter-coffee opinions."),
    ("arjun", "M", "W", 27, 24, 30, 5, "Learning the tabla, badly. Ask me about it anyway."),
    ("vikram", "M", "W", 29, 25, 32, 2, "Cricket on Sundays, sketchbook on weekdays."),
    ("meera", "W", "M", 27, 25, 32, 1, "Bookshop wanderer; always carrying one novel too many."),
    ("ananya", "W", "M", 25, 24, 30, 2, "Amateur baker. My banana bread has fans."),
    ("zoya", "W", "W", 26, 23, 30, 3, "Pottery classes and long walks."),
    ("divya", "W", "M", 28, 25, 33, 1, "Swims at 6 am. Please don't hold that against me."),
    ("tanvi", "W", "M", 27, 24, 32, 0, "Theatre on weekends, spreadsheets on weekdays."),
    ("kabir", "M", "W", 28, 24, 30, 4, "Cycles to work, complains about it daily."),
    ("rahul", "M", "W", 26, 23, 29, 4, "Board-game collector; teaches any game in five minutes."),
    ("dev", "M", "W", 30, 26, 33, 3, "Trying every dosa place in the city, one weekend at a time."),
    ("sameer", "M", "W", 25, 22, 28, 1, "Podcast addict, part-time plant parent."),
    ("nikhil", "M", "W", 27, 24, 31, 0, "Learning Kannada one auto ride at a time."),
    ("joseph", "M", "W", 26, 23, 30, 0, "Guitar, street food, terrible jokes."),
    ("farhan", "M", "M", 29, 25, 33, 2, "Runs half-marathons, cooks a serious biryani."),
]
E1_REQUESTS = "meera ananya zoya arjun kabir rahul dev vikram sameer farhan".split()
E2_REQUESTS = "divya tanvi dev vikram sameer nikhil joseph".split()
SCRIPTED_PICKS = (
    {"arjun": ("priya",), "kabir": ("priya", "ananya"), "ananya": ("kabir",), "meera": ("arjun",)},
    {"vikram": ("priya",), "dev": ("tanvi",), "tanvi": ("dev",)},
)


def persona_key(persona):
    """Map the moderator's login name to Appendix B's member key."""
    return "neha" if persona == "moderator" else persona


def seed(sandbox):
    """Create only this sandbox's named members, events and initial requests."""
    ist = ZoneInfo("Asia/Kolkata")
    today = timezone.localdate(sandbox.now(), ist)
    specs = [
        (3, time(17, 30), "evening", "The Filter Room (fictional café)", "12 Example Road, Indiranagar (fictional)", "Indiranagar"),
        (10, time(11), "brunch", "Sunday Brunch Room (fictional café)", "7 Sample Street, Koramangala (fictional)", "Koramangala"),
    ]
    events = []
    for days, hour, label, venue, address, area in specs:
        starts = datetime.combine(today + timedelta(days=days), hour, ist)
        events.append(Event.objects.create(
            sandbox=sandbox, title=f"{starts:%A} {label} table", venue_name=venue,
            venue_address=address, area=area, starts_at=starts, ends_at=starts + policy.TABLE_LENGTH,
        ))
    seating = events[0].seating_at
    members = []
    for key, gender, seeks, age, low, high, wait, line in ROSTER:
        kind = "persona" if key in PERSONAS else "synthetic"
        joined = seating - timedelta(weeks=wait, days=1)
        if key == "joseph":
            joined = seating + timedelta(days=3)
        members.append(Member(
            sandbox=sandbox, key=key, first_name=key.title(), gender=gender, seeks=seeks,
            age=age, age_min=low, age_max=high, area="Bengaluru", line=line,
            intent="Serious dating", kind=kind, driven=key == sandbox.lead_persona,
            joined_at=joined, free_credits=policy.FREE_FIRST_TABLE_CREDITS if kind == "persona" else 0,
        ))
    members.append(Member(sandbox=sandbox, key="neha", first_name="Neha", kind="moderator",
                          driven=sandbox.lead_persona == "moderator", joined_at=sandbox.now()))
    Member.objects.bulk_create(members)
    by_key = {member.key: member for member in members}
    first_keys = E1_REQUESTS + ([] if sandbox.lead_persona == "priya" else ["priya"])
    requests = []
    for event, keys in zip(events, (first_keys, E2_REQUESTS)):
        for key in keys:
            member = by_key[key]
            requests.append(SeatRequest(sandbox=sandbox, event=event, member=member,
                                        created_at=max(sandbox.now(), member.joined_at)))
    SeatRequest.objects.bulk_create(requests)
    Report.objects.create(sandbox=sandbox, reporter=by_key["meera"], subject=by_key["farhan"],
                          category="spam", severity="normal", context="line", created_at=sandbox.now(),
                          note="Seeded fictional report for moderator practice.")
    Block.objects.create(sandbox=sandbox, blocker=by_key["meera"], blocked=by_key["farhan"], created_at=sandbox.now())
