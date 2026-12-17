"""Fictional event times in seconds. Decide whether a queued follow-up is still eligible at dispatch."""
def decide(target, now, events):
    seen=set()
    for scope,kind,at in events:
        if scope != target or at > now:
            continue
        seen.add(kind)
    if seen & {"reply","booking","accepted"}:
        return "STOP"
    if "sent" in seen:
        return "SKIP_ALREADY_SENT"
    if "open" not in seen or seen - {"open","due"}:
        return "HOLD"
    return "ELIGIBLE" if "due" in seen else "WAIT"

q=("store-A","001")
base=[(q,"open",0),(q,"due",60)]
cases={
 "due":(base,"ELIGIBLE"),
 "reply_after_queue":(base+[(q,"reply",61)],"STOP"),
 "booking_at_dispatch":(base+[(q,"booking",65)],"STOP"),
 "accepted":(base+[(q,"accepted",40)],"STOP"),
 "other_store":(base+[(("store-B","001"),"reply",62)],"ELIGIBLE"),
 "retry":(base+[(q,"sent",63)],"SKIP_ALREADY_SENT"),
 "unknown_state":(base+[(q,"changed",62)],"HOLD"),
 "missing_quote":(base[1:],"HOLD"),
 "future_reply":(base+[(q,"reply",66)],"ELIGIBLE"),
 "early":(base[:1],"WAIT")}
for name,(events,want) in cases.items():
    for sequence in (events,events[::-1],events+events):
        assert decide(q,65,sequence)==want,name
    print(name,want)
