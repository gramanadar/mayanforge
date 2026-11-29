#!/usr/bin/env python3
"""Link and source check for the MF-52 Layer 3 index.

Compares the guide and the role index with Layer 3 v3.3. It is not reviewer
sign-off and it does not approve that document.
"""

from __future__ import annotations

import re
import sys
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/architecture/layer3/README.md"
INDEX = ROOT / "docs/architecture/layer3/role-workflow-index.md"
DOCS_README = ROOT / "docs/README.md"
BASELINE = ROOT / "docs/architecture/source-baseline.yaml"
LAYER3 = ROOT / "docs/architecture/layer3/MayanForge_Layer3_Architecture_v3_3.html"
LAYER3_NAME = "MayanForge_Layer3_Architecture_v3_3.html"
TICKET_README = ROOT / "architecture/l3/README.md"
TICKET_INDEX = ROOT / "architecture/l3/role-workflow-index.md"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


def plain(html: str) -> str:
    text = re.sub(r"<[^>]+>", " ", html)
    text = unescape(text).replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()


def html_ids(path: Path) -> set[str]:
    return set(re.findall(r'id="([^"]+)"', path.read_text(encoding="utf-8")))


def sections(html: str) -> dict[str, str]:
    parts = re.split(r'<section id="([^"]+)"[^>]*>', html)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}


def section_order(html: str) -> list[str]:
    return re.findall(r'<section id="([^"]+)"', html)


def table_rows(html_or_md: str) -> list[list[str]]:
    rows = []
    for raw in re.findall(r"<tr>(.*?)</tr>", html_or_md, flags=re.S):
        cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", raw, flags=re.S)
        rows.append([plain(cell) for cell in cells])
    return rows


def markdown_table(text: str, heading: str) -> list[list[str]]:
    body = text.split(heading, 1)[1]
    body = re.split(r"\n## ", body, maxsplit=1)[0]
    rows = []
    for line in body.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or set(cells[0]) <= {"-", " "}:
            continue
        if cells[0] in {"Role family", "UI agent name", "Component", "Group in section 18"}:
            continue
        rows.append(cells)
    return rows


def norm(value: str) -> str:
    value = unescape(value).replace("(", " ").replace(")", " ").replace(",", " ")
    return re.sub(r"\s+", " ", value).strip().lower()


def source_families(roles_html: str) -> list[str]:
    rows = table_rows(roles_html)
    families = []
    for cells in rows:
        if cells and cells[0] == "Role family":
            continue
        if cells and cells[0] == "UI agent name":
            break
        if cells:
            families.append(cells[0])
    return families


def source_agents(roles_html: str) -> dict[str, str]:
    rows = table_rows(roles_html)
    agents: dict[str, str] = {}
    started = False
    for cells in rows:
        if cells and cells[0] == "UI agent name":
            started = True
            continue
        if started and len(cells) >= 2:
            agents[cells[0]] = cells[1]
    return agents


def workflow_groups(contracts_html: str) -> dict[str, set[str]]:
    text = plain(contracts_html)
    match = re.search(r"workflow_kind \(v3\.3\):(.*?)StageOutputProduced", text, flags=re.S)
    if not match:
        fail("Layer 3 §18 has no workflow_kind (v3.3) list")
        return {}
    parts = re.split(r"\b(generation|execution|assistant)\s*:", match.group(1))
    groups: dict[str, set[str]] = {}
    for index in range(1, len(parts), 2):
        groups[parts[index]] = set(re.findall(r"\b[A-Z][A-Z0-9_]+\b", parts[index + 1]))
    return groups


def source_workflows(contracts_html: str) -> set[str]:
    kinds: set[str] = set()
    for group in workflow_groups(contracts_html).values():
        kinds.update(group)
    return kinds


def index_workflows(index: str) -> set[str]:
    kinds = set()
    for row in markdown_table(index, "## Workflow kinds"):
        if len(row) >= 2:
            kinds.update(re.findall(r"`([A-Z][A-Z0-9_]+)`", row[1]))
    return kinds


def check_links(markdown_path: Path) -> None:
    text = markdown_path.read_text(encoding="utf-8")
    for _label, target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://")):
            continue
        path_part, _, fragment = target.partition("#")
        if not path_part:
            continue
        resolved = (markdown_path.parent / path_part).resolve()
        if not resolved.exists():
            fail(f"{markdown_path.relative_to(ROOT)} links to missing path {target}")
            continue
        if fragment and resolved.is_file() and resolved.suffix.lower() == ".html":
            if fragment not in html_ids(resolved):
                fail(
                    f"{markdown_path.relative_to(ROOT)} links to missing "
                    f"anchor #{fragment} in {resolved.relative_to(ROOT)}"
                )


def check_section_labels(markdown: str, order: list[str], label: str) -> None:
    numbers = {sid: index for index, sid in enumerate(order, start=1)}
    for link_text, target in LINK_RE.findall(markdown):
        path_part, _, fragment = target.partition("#")
        if LAYER3_NAME not in path_part or not fragment:
            continue
        if fragment not in numbers:
            fail(f"{label} links to unknown Layer 3 anchor #{fragment}")
            continue
        marked = re.search(r"(?:§|Section)\s*(\d+)", link_text, flags=re.I)
        if marked:
            number = int(marked.group(1))
        elif re.match(r"\s*(\d+)", link_text):
            number = int(re.match(r"\s*(\d+)", link_text).group(1))
        else:
            continue
        if number != numbers[fragment]:
            fail(
                f"{label} labels #{fragment} as section {number:02d}; "
                f"source order says {numbers[fragment]:02d}"
            )


def clauses(sentence: str) -> list[str]:
    return [part for part in re.split(r"\s*;\s*", sentence) if part]


def claim_is_negated(clause: str, match_start: int) -> bool:
    before = clause[:match_start]
    return re.search(r"\b(not|no|never|without|nothing)\b", before, flags=re.I) is not None


def check_executed_claims(text: str, label: str) -> None:
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        for clause in clauses(sentence):
            executed = re.search(r"\b(executed|deployed)\b", clause, flags=re.I)
            if executed and not claim_is_negated(clause, executed.start()):
                fail(f"{label} claims execution or deployment: {clause.strip()}")
            ran = re.search(r"\bran\b", clause, flags=re.I)
            passed = re.search(r"\bpassed\b", clause, flags=re.I)
            workflow = re.search(r"\b[A-Z][A-Z0-9_]{2,}\b", clause)
            if passed and workflow and not claim_is_negated(clause, passed.start()):
                fail(f"{label} claims a workflow passed: {clause.strip()}")
            elif ran and passed and not claim_is_negated(clause, ran.start()):
                fail(f"{label} claims a run passed: {clause.strip()}")
            elif re.search(r"\bpassed on\b", clause, flags=re.I) and not (
                passed and claim_is_negated(clause, passed.start())
            ):
                fail(f"{label} claims a dated pass: {clause.strip()}")


OWNER_NEEDLE = {
    "Event Router / Inbox": "event router",
    "Workflow Orchestrator and DAG": "orchestrator",
    "Execution admission": "admission",
    "Harness Controller": "harness",
    "Role profiles and skills": "skill",
    "Tool Gateway": "tool gateway",
    "Sandbox Manager": "sandbox",
    "Stage-specific evaluation": "stage",
    "Independent Evaluation and test runners": "independent evaluation",
    "Evidence / Artifact Service": "artifact",
    "Progress-Aware Watchdog": "watchdog",
    "Release approval": "release",
}


def ownership_text(ownership_html: str) -> str:
    return plain(ownership_html).lower()


def missing_owner_rows(ownership_html: str) -> list[str]:
    text = ownership_text(ownership_html)
    return [name for name, needle in OWNER_NEEDLE.items() if needle not in text]


GAP_LABEL = {
    "Event Router / Inbox": "Event Router",
    "Execution admission": "Execution admission",
    "Stage-specific evaluation": "Stage-specific evaluation",
    "Sandbox Manager": "Sandbox Manager",
    "Progress-Aware Watchdog": "Watchdog",
}


def check_component_rows(guide: str, ownership_html: str) -> None:
    section = guide.split("## Find a component", 1)[1].split("## Stage evaluation", 1)[0]
    gap = section.split("Source gap:", 1)[-1].split("\n\n", 1)[0] if "Source gap:" in section else ""
    if "no owner row" not in gap.lower():
        fail("guide does not record the §04 owner-row gap")
    acceptance = guide.split("## Acceptance checks", 1)[-1]
    ac1 = next(
        (line for line in acceptance.splitlines() if "each execution component" in line.lower()),
        "",
    )
    for name in missing_owner_rows(ownership_html):
        label = GAP_LABEL.get(name, name)
        if label.lower() not in gap.lower():
            fail(f"source-gap note omits §04 gap {name}")
        if label.lower() not in ac1.lower():
            fail(f"AC1 row omits §04 gap {name}")
    rows = [
        line
        for line in section.splitlines()
        if line.startswith("| ")
        and not line.startswith("| ---")
        and not line.startswith("| Component")
    ]
    if len(rows) < 8:
        fail("component table has too few rows")
    for row in rows:
        if "#ownership" not in row:
            fail(f"component row does not link §04 #ownership: {row[:80]}")
        if "#contracts" not in row and "#api" not in row:
            fail(f"component row does not link §18 or §19: {row[:80]}")


def check_ui_version(guide: str, index: str) -> None:
    for label, text in (("guide", guide), ("index", index)):
        if "UI v6–v7" not in text:
            fail(f"{label} does not record the Layer 3 header UI v6–v7")
        if "reconciled with UI v7" not in text:
            fail(f"{label} does not record the Layer 3 footer UI v7")
        if "mayanforge_UI_v7.html" not in text:
            fail(f"{label} does not name the checkout UI v7 file")
        if "01, 02, 06, 09, and 27" not in text:
            fail(f"{label} does not list every section that says UI v6, including §27")
        if "four UI v6 steps" not in text:
            fail(f"{label} does not record §27 ADR-015")
        if "The source still says it reconciles UI v6" in text:
            fail(f"{label} restores the old UI v6 wording")
        if "not rewritten to v7" not in text:
            fail(f"{label} does not say the source still says v6 while the checkout file is v7")


def check_contract_attribution(guide: str) -> None:
    if "Section 18 calls" in guide or "normative proposals" in guide or "not frozen OpenAPI" in guide:
        fail("guide attributes normative proposals or frozen OpenAPI to §18")


def check_baseline_revision() -> None:
    text = BASELINE.read_text(encoding="utf-8")
    match = re.search(r"^revision:\s*(\S+)", text, flags=re.M)
    if not match or match.group(1) != "MF-44-r2":
        found = match.group(1) if match else "missing"
        fail(f"source baseline revision is {found}; expected MF-44-r2")
    if not re.search(r"^acceptance_check:\n  checked_on: 2026-11-20", text, flags=re.M):
        fail("MF-44-r1 acceptance_check date was changed")
    if "docs/decisions/ is empty. Layer 2 and Layer 3 still mention UI v6." not in text:
        fail("MF-44-r1 AC5 evidence text was rewritten")
    if "mf44_r2_note:" not in text:
        fail("MF-44-r2 observations are not in a separate note")
    d3 = re.search(r"- id: D3\n(.*)\n  - id: D4\n", text, flags=re.S)
    d3_text = d3.group(1) if d3 else ""
    if "01, 02, 06, 09, and 27" not in d3_text or "four UI v6 steps" not in d3_text:
        fail("baseline D3 sources omit §27 or ADR-015")
    if "UI v6–v7" not in d3_text or "reconciled with UI v7" not in d3_text:
        fail("baseline D3 sources omit the Layer 3 header or footer UI version")


def check_workflow_groups(index: str, groups: dict[str, set[str]]) -> None:
    for row in markdown_table(index, "## Workflow kinds"):
        if len(row) < 2:
            continue
        group = row[0].strip().lower()
        for kind in re.findall(r"`([A-Z][A-Z0-9_]+)`", row[1]):
            owners = [name for name, values in groups.items() if kind in values]
            if owners != [group]:
                fail(f"{kind} is grouped as {group}; §18 says {owners or 'absent'}")


def main() -> int:
    for path in (GUIDE, INDEX, LAYER3, DOCS_README, BASELINE):
        if not path.is_file():
            fail(f"missing required file {path.relative_to(ROOT)}")
    if TICKET_README.exists() or TICKET_INDEX.exists():
        fail("ticket paths architecture/l3/ were created; record that as a layout decision")
    if failures:
        for item in failures:
            print(f"FAIL {item}")
        return 1

    html = LAYER3.read_text(encoding="utf-8")
    guide = GUIDE.read_text(encoding="utf-8")
    index = INDEX.read_text(encoding="utf-8")
    order = section_order(html)
    body = sections(html)

    for anchor in (
        "executive",
        "ownership",
        "planes",
        "orchestrator",
        "harness",
        "roles",
        "contracts",
        "api",
        "watchdog",
    ):
        if anchor not in order:
            fail(f"Layer 3 v3.3 is missing #{anchor}")

    for label, text in (("guide", guide), ("index", index)):
        if "MF-52-r1" not in text:
            fail(f"{label} does not state revision MF-52-r1")
        if "Review status | Proposed" not in text:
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
    if "does not substitute" not in guide:
        fail("guide does not say Build tests do not substitute for independent verification")
    if "docs/decisions/` is absent" not in guide:
        fail("guide does not say docs/decisions/ is absent")

    families = source_families(body["roles"])
    index_families = [row[0] for row in markdown_table(index, "## Role families") if row]
    if families != index_families:
        fail(f"role families differ from §09: source={families} index={index_families}")

    agents = source_agents(body["roles"])
    index_agents = {
        row[0]: row[1] for row in markdown_table(index, "## Named UI agents") if len(row) >= 2
    }
    if set(agents) != set(index_agents):
        fail(
            "UI agent names differ from §09: "
            f"missing={sorted(set(agents) - set(index_agents))} "
            f"extra={sorted(set(index_agents) - set(agents))}"
        )
    for name, family in agents.items():
        if name not in index_agents:
            continue
        if norm(family) != norm(index_agents[name]):
            fail(f"UI agent {name!r} family is {index_agents[name]!r}; §09 says {family!r}")

    source_kinds = source_workflows(body["contracts"])
    index_kinds = index_workflows(index)
    if source_kinds != index_kinds:
        fail(
            "workflow kinds differ from §18: "
            f"missing={sorted(source_kinds - index_kinds)} "
            f"extra={sorted(index_kinds - source_kinds)}"
        )

    check_section_labels(guide, order, "guide")
    check_section_labels(index, order, "index")
    check_component_rows(guide, body["ownership"])
    check_executed_claims(guide, "guide")
    check_executed_claims(index, "index")
    check_ui_version(guide, index)
    check_contract_attribution(guide)
    check_baseline_revision()
    check_workflow_groups(index, workflow_groups(body["contracts"]))
    check_links(GUIDE)
    check_links(INDEX)
    check_links(DOCS_README)

    if failures:
        for item in failures:
            print(f"FAIL {item}")
        return 1

    print("PASS files exist")
    print("PASS revision MF-52-r1 and review status Proposed are explicit")
    print("PASS component rows link ownership and contract sections")
    print("PASS role families and UI agents match §09")
    print("PASS workflow kinds match §18")
    print("PASS section numbers match source order")
    print("PASS docs/README.md links resolve")
    print("PASS no executed or deployed claim")
    print("PASS reviewer walkthrough remains Not run")
    print(f"checked {GUIDE.relative_to(ROOT)}")
    print(f"checked {INDEX.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
