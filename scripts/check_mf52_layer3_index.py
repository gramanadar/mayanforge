#!/usr/bin/env python3
"""Link and text check for the MF-52 Layer 3 index.

This checks files, relative links, and required wording. It is not reviewer
sign-off and it does not approve Layer 3 v3.3.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/architecture/layer3/README.md"
INDEX = ROOT / "docs/architecture/layer3/role-workflow-index.md"
LAYER3 = ROOT / "docs/architecture/layer3/MayanForge_Layer3_Architecture_v3_3.html"
TICKET_README = ROOT / "architecture/l3/README.md"
TICKET_INDEX = ROOT / "architecture/l3/role-workflow-index.md"

FAMILIES = [
    "Requirements & Product",
    "Software Architecture",
    "Backend Engineering",
    "Frontend & UX",
    "Mobile & Client",
    "Data Engineering",
    "Analytics & BI",
    "Data Science & ML",
    "AI & Agent Engineering",
    "QA & Test Engineering",
    "Security & Compliance",
    "DevOps & Platform",
    "SRE & Operations",
    "Documentation & DevEx",
    "Integration & Specialized",
]

WORKFLOWS = [
    "INTAKE_ANALYZE",
    "REQUIREMENTS_DRAFT",
    "ARCHITECTURE_PROPOSALS",
    "SYSTEM_DESIGN_GENERATE",
    "BUILD_PLAN",
    "VERIFICATION_PLAN",
    "CHANGE_IMPACT_ANALYZE",
    "RELEASE_NOTES",
    "BUILD_EXECUTE",
    "BUILD_REPAIR",
    "VERIFICATION_RUN",
    "STAGE_ASSISTANT_QUERY",
    "STAGE_REVISION",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


def html_ids(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    return set(re.findall(r'id="([^"]+)"', text))


def check_links(markdown_path: Path) -> None:
    text = markdown_path.read_text(encoding="utf-8")
    for target in LINK_RE.findall(text):
        if target.startswith("http://") or target.startswith("https://"):
            continue
        path_part, _, fragment = target.partition("#")
        if not path_part:
            continue
        resolved = (markdown_path.parent / path_part).resolve()
        if not resolved.is_file():
            fail(f"{markdown_path.relative_to(ROOT)} links to missing file {target}")
            continue
        if fragment and resolved.suffix.lower() == ".html":
            ids = html_ids(resolved)
            if fragment not in ids:
                fail(
                    f"{markdown_path.relative_to(ROOT)} links to missing "
                    f"anchor #{fragment} in {resolved.relative_to(ROOT)}"
                )


def main() -> int:
    for path in (GUIDE, INDEX, LAYER3):
        if not path.is_file():
            fail(f"missing required file {path.relative_to(ROOT)}")
    if TICKET_README.exists() or TICKET_INDEX.exists():
        fail("ticket paths architecture/l3/ were created; record that as a layout decision")

    if failures:
        for item in failures:
            print(f"FAIL {item}")
        return 1

    guide = GUIDE.read_text(encoding="utf-8")
    index = INDEX.read_text(encoding="utf-8")
    layer3_ids = html_ids(LAYER3)

    for anchor in (
        "executive",
        "architecture",
        "planes",
        "orchestrator",
        "harness",
        "roles",
        "stage-evaluation",
        "skills",
        "tool",
        "events",
        "watchdog",
        "verification",
        "release",
        "contracts",
        "scenario",
    ):
        if anchor not in layer3_ids:
            fail(f"Layer 3 v3.3 is missing #{anchor}")

    for label, text in (("guide", guide), ("index", index)):
        if "MF-52-r1" not in text:
            fail(f"{label} does not state revision MF-52-r1")
        if "Review status | Proposed" not in text and "| Review status | Proposed |" not in text:
            fail(f"{label} does not state review status Proposed")
        if "Layer 3 reviewer" not in text:
            fail(f"{label} does not name the Layer 3 reviewer owner role")
        if "v3.3" not in text:
            fail(f"{label} does not name Layer 3 v3.3")

    if "not a required microservice" not in guide:
        fail("guide does not say a role family is not a required microservice")
    if "Not run" not in guide:
        fail("guide does not leave the reviewer walkthrough Not run")
    if "independent Verification" not in guide:
        fail("guide does not require independent verification for a quality claim")
    if "does not substitute" not in guide and "do not substitute" not in guide.lower():
        fail("guide does not say Build tests do not substitute for independent verification")

    for family in FAMILIES:
        if family not in index:
            fail(f"role index is missing family {family}")
    if index.count("Harness profile") < 1:
        fail("role index does not describe families as Harness profiles")
    if "not a required microservice" not in index:
        fail("role index does not say a family is not a required microservice")
    if "not a role profile" not in index:
        fail("role index does not keep the Independent Evaluation Engine out of the role profiles")
    for kind in WORKFLOWS:
        if f"`{kind}`" not in index:
            fail(f"role index is missing workflow kind {kind}")
    if "No MayanForge execution" not in index:
        fail("role index does not mark workflow kinds as unexecuted")
    if "illustrative until implemented" not in index:
        fail("role index does not mark the worked example as illustrative")

    check_links(GUIDE)
    check_links(INDEX)

    if failures:
        for item in failures:
            print(f"FAIL {item}")
        return 1

    print("PASS files exist")
    print("PASS revision MF-52-r1 and review status Proposed are explicit")
    print("PASS component, role, and workflow links resolve")
    print("PASS role families are Harness profiles, not required microservices")
    print("PASS quality wording requires independent verification")
    print("PASS workflow kinds are marked proposed and unexecuted")
    print("PASS reviewer walkthrough remains Not run")
    print(f"checked {GUIDE.relative_to(ROOT)}")
    print(f"checked {INDEX.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
