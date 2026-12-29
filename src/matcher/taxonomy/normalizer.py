from dataclasses import dataclass, asdict

@dataclass
class SkillResult:
    canonical_skills: list[str]
    matched_aliases: list[str]

import json 
import re 

with open("data/taxonomy.json" , encoding= "utf-8") as f:
    taxonomy = json.load(f)

def extract_skills(text : str)->dict :
    text = re.sub(r"<.*?>", "", text)
    text = text.lower()
    skills  = set()
    found = set()

    for skill , aliases in taxonomy.items():
        for alias in aliases : 
            pattern = r"(?<![a-z0-9_+#.])" + re.escape(alias) + r"(?![a-z0-9_+#])(?!\.[a-z0-9])"
            if re.search(pattern , text ) :
                skills.add(skill)
                found.add(alias)

    return { "canonical_skills" : sorted(skills),
             "matched_aliases" : sorted(found)}







