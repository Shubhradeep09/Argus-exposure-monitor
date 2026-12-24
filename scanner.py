import database
from collectors import NotRun, github, lookalike, kev

SOURCES = {"GitHub leaks": github.collect,
           "Look-alike domains": lookalike.collect,
           "Exploited software flaws": kev.collect}

def scan(watch):
    """Run every check. Returns (source, status, message) for each one."""
    db = database.connect(database.path_for(watch["domain"]))
    report = []
    for name, collect in SOURCES.items():
        try:
            new = database.save(db, collect(watch))
            report.append((name, "done", f"{new} new finding(s)"))
        except NotRun as e:
            report.append((name, "not run", str(e)))
        except Exception as e:   # one broken source must not stop the others
            report.append((name, "failed", str(e)))
    db.close()
    return report
