#!/usr/bin/env python3
"""E2 (Gate A, findings F06 and F08): can shared demo logins give each evaluator an isolated,
resettable synthetic world, with intentional pairing and scoped roles?

A disposable local probe, not product code and not a stack choice. It starts a tiny HTTP
server on 127.0.0.1 (standard library, in-memory state, synthetic data only) and drives it with
independent cookie jars that stand in for separate browsers. Model under test:

  * Demo logins are shared (the brief asks for "some user ids and passwords"). Each login
    creates a NEW sandbox: a private copy of the synthetic world with its own clock.
  * The only way into someone else's sandbox is a one-time, persona-specific pair link that its
    owner creates, used to show both sides of a mutual match with two browsers.
  * Every object lookup is scoped to the caller's sandbox, then to the caller's persona or
    role. Unknown or out-of-scope objects return 404, so existence is not confirmed.
  * Reset and clock changes act on the caller's sandbox only. No global admin action exists.

Usage: python3 -I experiments/gateA/e2_isolation_probe.py
"""
import hmac
import json
import os
import secrets
import threading
import time
import urllib.error
import urllib.request
from http.cookiejar import CookieJar
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e2_results.json")
# Synthetic demo credentials, published on purpose for evaluators; they unlock sandboxes only.
DEMO_USERS = {"asha.demo": ("tablemates-demo-1", "asha", "member"),
              "ravi.demo": ("tablemates-demo-2", "ravi", "member"),
              "mod.demo": ("tablemates-demo-3", "mod", "moderator")}
LOCK = threading.Lock()
STATE = {"sandboxes": {}, "sessions": {}, "pair_tokens": {}}


def seed():
    return {"clock_h": 0, "events": {"ev-sat": {"capacity": 6, "taken": 0}},
            "bookings": {}, "reports": {}}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, body=None, cookie=None):
        data = json.dumps(body or {}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        if cookie:
            self.send_header("Set-Cookie", "sid=%s; HttpOnly; SameSite=Lax; Path=/" % cookie)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def session(self):
        raw = self.headers.get("Cookie", "")
        sid = dict(p.strip().split("=", 1) for p in raw.split(";") if "=" in p).get("sid")
        return STATE["sessions"].get(sid)

    def do_POST(self):
        with LOCK:
            self.route("POST")

    def do_GET(self):
        with LOCK:
            self.route("GET")

    def route(self, method):
        path = self.path
        if method == "POST" and path == "/login":
            return self.login(self.body())
        s = self.session()
        if s is None:
            return self.reply(401, {"error": "not signed in"})
        sb = STATE["sandboxes"][s["sandbox"]]
        if method == "GET" and path == "/me":
            return self.reply(200, {"persona": s["persona"], "role": s["role"],
                                    "clock_h": sb["clock_h"], "sandbox_label": s["sandbox"][:6]})
        if method == "GET" and path == "/events/ev-sat":
            return self.reply(200, sb["events"]["ev-sat"])
        if method == "POST" and path == "/bookings":
            ev = sb["events"].get(self.body().get("event_id"))
            if ev is None:
                return self.reply(404, {"error": "no such event"})
            if any(b["owner"] == s["persona"] for b in sb["bookings"].values()):
                return self.reply(409, {"error": "already booked"})
            if ev["taken"] >= ev["capacity"]:
                return self.reply(409, {"error": "full"})
            ev["taken"] += 1
            bid = secrets.token_hex(16)
            sb["bookings"][bid] = {"owner": s["persona"], "event": "ev-sat"}
            return self.reply(201, {"booking_id": bid})
        if method == "GET" and path == "/bookings":
            return self.reply(200, {"bookings": [k for k, b in sb["bookings"].items()
                                                 if b["owner"] == s["persona"]]})
        if method == "GET" and path.startswith("/bookings/"):
            b = sb["bookings"].get(path.rsplit("/", 1)[1])
            if b is None or (b["owner"] != s["persona"] and s["role"] != "moderator"):
                return self.reply(404, {"error": "not found"})
            return self.reply(200, b)
        if method == "POST" and path == "/reports":
            rid = secrets.token_hex(8)
            sb["reports"][rid] = {"by": s["persona"], "about": self.body().get("about")}
            return self.reply(201, {"report_id": rid})
        if method == "GET" and path == "/moderation/reports":
            if s["role"] != "moderator":
                return self.reply(403, {"error": "moderators only"})
            return self.reply(200, {"reports": list(sb["reports"].values())})
        if method == "POST" and path == "/clock/advance":
            sb["clock_h"] += int(self.body().get("hours", 0))
            return self.reply(200, {"clock_h": sb["clock_h"]})
        if method == "POST" and path == "/reset":
            STATE["sandboxes"][s["sandbox"]] = seed()
            return self.reply(200, {"reset": True})
        if method == "POST" and path == "/pair-link":
            persona = self.body().get("persona")
            if persona == s["persona"] or persona not in {"asha", "ravi"}:
                return self.reply(400, {"error": "invalid persona"})
            tok = secrets.token_urlsafe(24)
            STATE["pair_tokens"][tok] = {"sandbox": s["sandbox"], "persona": persona,
                                         "expires": time.time() + 1800, "used": False}
            return self.reply(201, {"pair_token": tok})
        return self.reply(404, {"error": "no such endpoint"})

    def login(self, b):
        user = DEMO_USERS.get(b.get("user", ""))
        if user is None or not hmac.compare_digest(user[0], str(b.get("password", ""))):
            return self.reply(401, {"error": "bad credentials"})
        _, persona, role = user
        tok = b.get("pair_token")
        if tok:
            t = STATE["pair_tokens"].get(tok)
            if not t or t["used"] or t["expires"] < time.time() or t["persona"] != persona:
                return self.reply(403, {"error": "pair link invalid, used, expired or for another persona"})
            t["used"] = True
            sandbox = t["sandbox"]
        else:
            sandbox = secrets.token_hex(16)
            STATE["sandboxes"][sandbox] = seed()
        sid = secrets.token_urlsafe(32)
        STATE["sessions"][sid] = {"sandbox": sandbox, "persona": persona, "role": role}
        return self.reply(200, {"persona": persona, "role": role}, cookie=sid)


class Server(ThreadingHTTPServer):
    # Run 1 used the default listen backlog of 5; 20 simultaneous connections then hit
    # "connection reset by peer" in the harness before reaching the handler. A larger backlog
    # is a harness setting, not part of the isolation model under test.
    request_queue_size = 128
    daemon_threads = True


class Browser:
    """One evaluator's browser: its own cookie jar."""

    def __init__(self, base):
        self.base = base
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))

    def call(self, method, path, body=None, raw_cookie=None):
        req = urllib.request.Request(self.base + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Content-Type": "application/json"})
        if raw_cookie:
            req.add_header("Cookie", raw_cookie)
        try:
            with self.op.open(req, timeout=10) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}")

    def login(self, user, pair_token=None):
        pw = DEMO_USERS[user][0]
        body = {"user": user, "password": pw}
        if pair_token:
            body["pair_token"] = pair_token
        return self.call("POST", "/login", body)


def run_tests(base):
    results = []

    def check(name, cond, evidence):
        results.append({"test": name, "passed": bool(cond), "evidence": evidence})

    e1, e2 = Browser(base), Browser(base)
    e1.login("asha.demo")
    e2.login("asha.demo")
    s1, b1 = e1.call("POST", "/bookings", {"event_id": "ev-sat"})
    me1, me2 = e1.call("GET", "/me")[1], e2.call("GET", "/me")[1]
    l2 = e2.call("GET", "/bookings")[1]
    check("T1 same demo login in two browsers gives two separate sandboxes",
          me1["sandbox_label"] != me2["sandbox_label"] and l2["bookings"] == [] and s1 == 201,
          {"labels": [me1["sandbox_label"], me2["sandbox_label"]], "e2_bookings": l2})

    code, body = e2.call("GET", "/bookings/" + b1["booking_id"])
    check("T2 another sandbox cannot read an object by its id (404, existence not confirmed)",
          code == 404, {"status": code})

    e1.call("POST", "/clock/advance", {"hours": 48})
    c1, c2 = e1.call("GET", "/me")[1]["clock_h"], e2.call("GET", "/me")[1]["clock_h"]
    check("T3 advancing the clock affects only the caller's sandbox", c1 == 48 and c2 == 0,
          {"e1_clock": c1, "e2_clock": c2})

    _, b2 = e2.call("POST", "/bookings", {"event_id": "ev-sat"})
    e1.call("POST", "/reset")
    l1, l2 = e1.call("GET", "/bookings")[1], e2.call("GET", "/bookings")[1]
    check("T4 reset clears only the caller's sandbox",
          l1["bookings"] == [] and l2["bookings"] == [b2["booking_id"]], {"e1": l1, "e2": l2})

    e1.call("POST", "/reports", {"about": "ravi"})
    mod = Browser(base)
    mod.login("mod.demo")
    mcode, mrep = mod.call("GET", "/moderation/reports")
    ecode, _ = e1.call("GET", "/moderation/reports")
    check("T5 moderator sees only its own sandbox; members cannot open moderation",
          mcode == 200 and mrep["reports"] == [] and ecode == 403,
          {"moderator_status": mcode, "moderator_reports": mrep, "member_status": ecode})

    pc, pl = e1.call("POST", "/pair-link", {"persona": "ravi"})
    e3 = Browser(base)
    jc, _ = e3.login("ravi.demo", pl["pair_token"])
    e1.call("POST", "/bookings", {"event_id": "ev-sat"})
    rc, rb = e3.call("POST", "/bookings", {"event_id": "ev-sat"})
    t1, t3 = e1.call("GET", "/events/ev-sat")[1]["taken"], e3.call("GET", "/events/ev-sat")[1]["taken"]
    asha_booking = e1.call("GET", "/bookings")[1]["bookings"][0]
    xcode, _ = e3.call("GET", "/bookings/" + asha_booking)
    check("T6 a pair link joins one second browser to the same sandbox, as the other persona,"
          " and personas still cannot read each other's private objects",
          pc == 201 and jc == 200 and rc == 201 and t1 == t3 == 2 and xcode == 404,
          {"seats_taken_seen_by_asha": t1, "seats_taken_seen_by_ravi": t3,
           "ravi_reads_asha_booking": xcode})

    e4 = Browser(base)
    reuse, _ = e4.login("ravi.demo", pl["pair_token"])
    _, pl2 = e1.call("POST", "/pair-link", {"persona": "ravi"})
    wrong, _ = Browser(base).login("asha.demo", pl2["pair_token"])
    check("T7 pair links are single-use and persona-specific", reuse == 403 and wrong == 403,
          {"reuse_status": reuse, "wrong_persona_status": wrong})

    gcode, _ = e1.call("POST", "/admin/reset-all")
    check("T8 no global reset or admin endpoint exists", gcode == 404, {"status": gcode})

    n1, _ = Browser(base).call("GET", "/me")
    n2, _ = Browser(base).call("GET", "/me", raw_cookie="sid=" + secrets.token_urlsafe(32))
    check("T9 missing or forged session is refused", n1 == 401 and n2 == 401,
          {"missing": n1, "forged": n2})

    outcomes, threads = [], []

    errors = []

    def worker():
        try:
            b = Browser(base)
            b.login("asha.demo")
            b.call("POST", "/bookings", {"event_id": "ev-sat"})
            outcomes.append((b.call("GET", "/me")[1]["sandbox_label"],
                             len(b.call("GET", "/bookings")[1]["bookings"]),
                             b.call("GET", "/events/ev-sat")[1]["taken"]))
        except Exception as exc:  # recorded, so a harness failure cannot pass silently
            errors.append(repr(exc))

    for _ in range(20):
        threads.append(threading.Thread(target=worker))
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    check("T10 twenty concurrent logins with the same credentials get twenty isolated sandboxes",
          not errors and len({o[0] for o in outcomes}) == 20
          and all(o[1] == 1 and o[2] == 1 for o in outcomes),
          {"errors": errors, "distinct_sandboxes": len({o[0] for o in outcomes}),
           "each_sees_one_booking_and_one_seat_taken": all(o[1] == 1 and o[2] == 1 for o in outcomes)})
    return results


def main():
    server = Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % server.server_address[1]
    t0 = time.time()
    results = run_tests(base)
    server.shutdown()
    out = {"passed": "%d/%d" % (sum(r["passed"] for r in results), len(results)),
           "results": results, "runtime_seconds": round(time.time() - t0, 2),
           "limits": ["single in-memory process on 127.0.0.1; no deployment, host or database",
                      "a global lock serialises requests, so it does not test real concurrency control",
                      "no CSRF, XSS, rate-limit or session-expiry tests; those belong to architecture"]}
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("E2 passed", out["passed"])
    for r in results:
        print(" ", "PASS" if r["passed"] else "FAIL", r["test"])


if __name__ == "__main__":
    main()
