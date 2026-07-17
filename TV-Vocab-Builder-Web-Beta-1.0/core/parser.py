
import re

def parse_episode(text):
    m=re.search(r"(.*?)[ ._-]*S(\d+)E(\d+)", text, re.I)
    if m:
        return {
            "title":m.group(1).strip(),
            "season":m.group(2),
            "episode":m.group(3)
        }
    return {"title":text}
