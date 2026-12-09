"""Transparent topic rules (v2). A review can match several topics. Matched on lower-cased English text.
v2 was refined using validation reviews 1-150 only; reviews 151-300 are the held-out test set."""
import re
TOPICS = {
    "Paywall & Coins": r"\bcoins?\b|\bpoints?\b|\bunlock\w*|\blocked\b|\bpaywall"
        r"|(have|had|has|need|needs|got|get|forced|make you|makes you|making you|wants you|want you|keeps? trying to make (me|you)) to (o?pay|buy|purchase)"
        r"|\bpay to\b|pay (for|per) (each|every|the)? ?episodes?|buy (more )?(episodes|coins)|\bfree\b|\bpaying for it"
        r"|(per ?day|a day|daily limit|each day|until the next day|limit per)|only (get|got|allowed|able)? ?(to (watch|unlock|open) )?\d+ (free )?(episodes|videos|ads|adds|clips)"
        r"|(full|whole|entire|rest of the) (movie|series|story|show|episodes?|thing)|watch the rest|\bcheck.?in|\brewards?\b|\bbonus",
    "Price & Value": r"expensive|overpriced|\bpric(e|ey|ing)\b|rip.?off|not worth|worth (it|the|every)|costly|\bcost(s)?\b|too much (money|for)|is too much|\bcheap(er)?\b|afford"
        r"|waste of (your |my )?money|spend(ing)? (more )?money|money hungry|\bgreedy\b|\$\d+(\.\d+)? (for|to watch|per|a week|/wk)|\d+ dollars (a|per) (week|month)",
    "Ads": r"\bads?\b|\badds\b|advert\w*|commercials?\b",
    "Subscription & Billing": r"subscri\w*|\bcancel\w*|\brefund\w*|charg(ed|ing|e me|es)|\bbill(ed|ing)\b|\bbank\b|\bcard\b|auto.?(renew|pay)|\btrial\b|\bvip\b|membership|weekly (fee|payment|plan|sub)",
    "Trust & Scam": r"\bscam\w*|fraud\w*|false(ly)? advertis\w*|misleading|\bst(ole|eal\w*)\b|deceptive|predatory|\blie(s|d)?\b|\bliars?\b|\blying\b|cheat\w*|\bfalse\b"
        r"|(say|says|said|claim\w*|advertis\w*|promis\w*|ads? (say|says|show)|supposed to be)[^.!?]{0,40}\bfree\b",
    "Story & Content": r"\bstor(y|ies)\b|\bplot\b|\bacting\b|\bactors?\b|\bactress\w*|storyline|\bdramm?as?\b|\bgrama\b|\bshows?\b|(?<!full )(?<!whole )(?<!entire )(?<!unlock )\b(series|movies?)\b"
        r"|\bending\b|characters?|\bromance\b|\bcontent\b|\bcliff.?hang\w*|\bshorts\b|\bfilms?\b|\bnovels?\b|\bgenres?\b|\bjustice\b|\bmythical\b",
    "App Problems": r"crash\w*|\bbugs?\b|bugg\w*|glitch\w*|\bload(ing)?\b|buffer\w*|freez\w*|black screen|\berrors?\b|\blag\w*|won'?t (play|open|load|work)|doesn'?t (play|open|load|work)"
        r"|(not|isn'?t) (working|loading)|keeps? (stopping|closing)|kicks? (me |you )?out|shuts? down|connection|went missing|never (showed|appeared|received)|(coins|points) (never|won'?t|didn'?t)",
    "Translation & Dubbing": r"translat\w*|subtitl\w*|\bdub(bed|bing|s)?\b|\bcaptions?\b|\blanguages?\b|voice.?over",
    "AI-made Content": r"\bai\b|\ba\.i\.?|ai.?generated|artificial intelligence|\bgenerated\b",
    "Customer Support": r"customer (service|support|care)|\bsupport\b|no (response|reply)|contact(ed)? (them|support|the)|\bemail(ed)?\b",
}
COMPILED = {k: re.compile(v, re.I) for k, v in TOPICS.items()}
def topics_for(text):
    t = text or ""
    return [k for k, rx in COMPILED.items() if rx.search(t)]
