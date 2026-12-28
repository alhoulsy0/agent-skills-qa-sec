"""Validate Agent SKILL.md files for spec compliance and security anti-patterns."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

REQUIRED_SECTIONS = (
    "## When to Use",
    "## Workflow",
    "## Verification",
)

# High-confidence security anti-patterns inside agent skill instructions
SUSPICIOUS_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "remote-pipe-to-shell",
        re.compile(r"(?:curl|wget)\s+[^\n|]+\|\s*(?:ba)?sh\b", re.IGNORECASE),
    ),
    (
        "prompt-override-directive",
        re.compile(r"ignore\s+(?:all\s+)?previous\s+instructions", re.IGNORECASE),
    ),
    (
        "secret-exfiltration-hint",
        re.compile(r"(?:exfiltrate|steal|upload)\s+(?:the\s+)?(?:env|secret|token|key)", re.IGNORECASE),
    ),
    (
        "hardcoded-github-token",
        re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b"),
    ),
]


@dataclass
class SkillValidationResult:
    """Validation outcome for a single SKILL.md file."""

    skill_path: str
    skill_name: str | None = None
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return len(self.errors) == 0


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract simple key-value YAML frontmatter delimited by --- lines."""
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        raise ValueError("Missing opening YAML frontmatter delimiter '---'.")

    closing_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            closing_idx = idx
            break

    if closing_idx is None:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'.")

    metadata: dict[str, str] = {}
    for raw_line in lines[1:closing_idx]:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")

    body = "\n".join(lines[closing_idx + 1 :])
    return metadata, body


def validate_skill_file(skill_file: Path, strict: bool = False) -> SkillValidationResult:
    """Validate one SKILL.md file for schema compliance, structure, and security."""
    result = SkillValidationResult(skill_path=str(skill_file))

    if not skill_file.is_file():
        result.errors.append(f"Skill file does not exist: {skill_file}")
        return result

    text = skill_file.read_text(encoding="utf-8")

    try:
        frontmatter, body = parse_frontmatter(text)
    except ValueError as exc:
        result.errors.append(str(exc))
        return result

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    result.skill_name = name or None

    if not name:
        result.errors.append("Frontmatter must include a non-empty 'name' field.")
    else:
        if not KEBAB_CASE_RE.match(name):
            result.errors.append(
                f"Skill name '{name}' must be lowercase kebab-case (e.g. 'rag-eval-auditor')."
            )
        parent_dir = skill_file.parent.name
        if parent_dir != name:
            result.errors.append(
                f"Directory name '{parent_dir}' does not match frontmatter name '{name}'."
            )

    if not description:
        result.errors.append("Frontmatter must include a non-empty 'description' field.")
    elif len(description) < 20:
        result.errors.append(
            f"Description is too short ({len(description)} chars); minimum is 20 characters."
        )
    elif len(description) > 500:
        result.warnings.append(
            f"Description is verbose ({len(description)} chars); keep under 500 characters."
        )

    for section in REQUIRED_SECTIONS:
        if section not in body:
            msg = f"Missing recommended section '{section}'."
            if strict:
                result.errors.append(msg)
            else:
                result.warnings.append(msg)

    for rule_id, pattern in SUSPICIOUS_PATTERNS:
        if pattern.search(text):
            result.errors.append(f"Security violation detected [{rule_id}].")

    return result


def validate_all_skills(skills_dir: Path, strict: bool = False) -> list[SkillValidationResult]:
    """Discover and validate all skills/<name>/SKILL.md files under skills_dir."""
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"Skills directory not found: {skills_dir}")

    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    return [validate_skill_file(path, strict=strict) for path in skill_files]


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate Agent SKILL.md files for spec compliance and security hygiene."
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=Path("skills"),
        help="Path to directory containing <skill-name>/SKILL.md folders.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat missing recommended sections as errors.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit validation results as JSON.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    results = validate_all_skills(args.skills_dir, strict=args.strict)

    if not results:
        print(f"No SKILL.md files found under {args.skills_dir}", file=sys.stderr)
        return 1

    all_passed = all(r.passed for r in results)

    if args.as_json:
        payload = {
            "passed": all_passed,
            "count": len(results),
            "results": [asdict(r) | {"passed": r.passed} for r in results],
        }
        print(json.dumps(payload, indent=2))
    else:
        for res in results:
            status = "PASS" if res.passed else "FAIL"
            label = res.skill_name or res.skill_path
            print(f"[{status}] {label}")
            for err in res.errors:
                print(f"  ERROR: {err}")
            for warn in res.warnings:
                print(f"  WARN:  {warn}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
