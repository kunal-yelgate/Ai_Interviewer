import re


def find_evidence(resume_text: str, requirement_name: str) -> list[str]:
    lines = [line.strip() for line in resume_text.splitlines() if line.strip()]
    matches = []
    pattern = re.compile(re.escape(requirement_name), re.I)
    for line in lines:
        if pattern.search(line):
            matches.append(line[:300])
    if not matches:
        words = [word.lower() for word in re.findall(r"[A-Za-z][A-Za-z0-9+#.-]*", requirement_name) if len(word) > 2]
        for line in lines:
            if any(word in line.lower() for word in words):
                matches.append(line[:300])
            if len(matches) >= 3:
                break
    return matches[:3]
