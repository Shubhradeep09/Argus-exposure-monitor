import socket
from matcher import finding

SWAPS = {"o": "0", "l": "1", "i": "1", "e": "3", "a": "4", "m": "rn"}

def variants(domain):
    name, _, tld = domain.partition(".")
    out = set()
    for i, c in enumerate(name):
        out.add(name[:i] + name[i + 1:])            # missing letter
        out.add(name[:i] + c + name[i:])            # doubled letter
        if c in SWAPS:
            out.add(name[:i] + SWAPS[c] + name[i + 1:])
    out |= {name + "-login", name + "-pay", name + "-support"}
    names = {f"{n}.{tld}" for n in out if n and n != name}
    return sorted(names | {f"{name}.{t}" for t in ("com", "net", "co") if t != tld})

def resolves(domain):
    try:
        socket.getaddrinfo(domain, None)
        return True
    except OSError:
        return False

def collect(watch, check=resolves):
    return [finding("lookalike", "Look-alike domain", "medium", d, d,
                    "Check who owns it; do not enter any login details")
            for d in variants(watch["domain"]) if check(d)]
