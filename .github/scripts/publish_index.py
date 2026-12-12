"""Update the launcher's public catalog after the signed game packages are available."""
import base64
import json
import os
import re
import subprocess

repo = os.environ["GITHUB_REPOSITORY"]
required = {"helium-linux-x86_64.tar.gz", "helium-macos-arm64.zip", "helium-windows-x64.zip"}
pages = json.loads(subprocess.check_output(
    ["gh", "api", "--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"]
))
catalog = []
for page in pages:
    for release in page:
        tag = release["tag_name"]
        if release["draft"] or not re.fullmatch(r"helium-\d{1,4}\.\d{1,4}(?:\.\d{1,4})?", tag):
            continue
        assets = {a["name"]: a["size"] for a in release["assets"] if a["state"] == "uploaded" and a["size"] > 0}
        if not required.union({"SHA256SUMS", "SHA256SUMS.sig"}).issubset(assets):
            raise ValueError(f"Incomplete signed release {tag}")
        record = {k: release[k] for k in ("tag_name", "name", "body", "published_at", "prerelease")}
        record["assets"] = [{"name": name, "size": assets[name]} for name in sorted(required)]
        catalog.append(record)
catalog.sort(key=lambda r: tuple(map(int,r["tag_name"][7:].split("."))), reverse=True)
if not any(r["tag_name"] == os.environ["GITHUB_REF_NAME"] for r in catalog):
    raise ValueError("The new release is missing from GitHub's release list")
content = (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode()
endpoint = f"repos/{repo}/contents/versions.json"
current = json.loads(subprocess.check_output(["gh", "api", endpoint + "?ref=main"]))
if content != base64.b64decode(current["content"]):
    payload = {"message": "Update the signed Helium release catalog", "branch": "main",
               "sha": current["sha"], "content": base64.b64encode(content).decode()}
    subprocess.run(["gh", "api", "--silent", "--method", "PUT", endpoint, "--input", "-"],
                   input=json.dumps(payload).encode(), check=True)
print(f"Published {len(catalog)} game versions.")
