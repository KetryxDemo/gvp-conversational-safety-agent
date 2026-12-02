"""Normalise pytest-bdd cucumber JSON for Ketryx.

pytest-bdd writes feature URIs relative to the features folder and tag names without '@'.
Ketryx parses the .feature files at their repo path (system/features/...), so rewrite the URI
to the repo-relative path and restore the '@' prefix on tags.
"""
import json
import sys

path, prefix = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "system/"
data = json.load(open(path))
for feature in data:
    if not feature["uri"].startswith(prefix):
        feature["uri"] = prefix + feature["uri"]
    for el in [feature] + feature.get("elements", []):
        for t in el.get("tags", []):
            if not t["name"].startswith("@"):
                t["name"] = "@" + t["name"]
json.dump(data, open(path, "w"), indent=1)
print(f"normalised {sum(len(f.get('elements', [])) for f in data)} scenarios in {path}")
