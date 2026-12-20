"""Dependency-free integrity checks for the MisterDesign Motion Design Skill.

Run from the repository root with:
    python -m unittest discover -s tests -v
"""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]

ENTRYPOINTS = [
    "AGENTS.md",
    "README.md",
    ".agents/skills/motion-design-master/SKILL.md",
    "MASTER_MOTION_DESIGNER_PROMPT.md",
    "PROMPT_DEMARRAGE_UNIQUE.md",
    "CORE_SYSTEM/INSTRUCTION_SOURCE_OF_TRUTH.md",
]

REQUIRED_FILES = [
    "AI_SYSTEM/REGLES_PERMANENTES.md",
    "CORE_SYSTEM/MASTER_MOTION_DESIGNER_PROTOCOL.md",
    "BRAND_ASSET_SYSTEM/PRODUCER_IDENTITY_MANDATORY_PROTOCOL.md",
    "BRAND_ASSET_SYSTEM/PRODUCER_BRAND_CINEMATIC_INTEGRATION.md",
    "BRAND_ASSET_SYSTEM/OFFICIAL_LOGO_AND_DEFAULT_FORMAT_PROTOCOL.md",
    "SOCIAL_GROWTH_SYSTEM/SOCIAL_CTA_MASTER_PROTOCOL.md",
    "SOCIAL_GROWTH_SYSTEM/CTA_QUALITY_CONTROL.md",
    "QUALITY_SYSTEM/EXPORT_VERIFICATION_GATE.md",
    "MOTION_REFERENCE_INTELLIGENCE/README.md",
    "MOTION_REFERENCE_INTELLIGENCE/MASTER_MRI_PROMPT.md",
    "MOTION_REFERENCE_INTELLIGENCE/ANALYSIS_PROTOCOL.md",
    "MOTION_REFERENCE_INTELLIGENCE/RECONSTRUCTION_REPORT_STANDARD.md",
    "MOTION_REFERENCE_INTELLIGENCE/BRANCH_WORKFLOW.md",
    "MOTION_REFERENCE_INTELLIGENCE/KNOWLEDGE_LIBRARY_PROTOCOL.md",
    "MOTION_REFERENCE_INTELLIGENCE/QUALITY_CONTROL.md",
]

def read_repo_file(relative_path):
    return (ROOT / relative_path).read_text(encoding="utf-8")

class SkillIntegrityTests(unittest.TestCase):
    def test_required_canonical_documents_exist(self):
        for relative_path in ENTRYPOINTS + REQUIRED_FILES:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file(), relative_path)

    def test_skill_frontmatter_has_required_metadata(self):
        skill = read_repo_file(".agents/skills/motion-design-master/SKILL.md")
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill, re.S)
        self.assertIsNotNone(match, "YAML frontmatter missing or malformed")
        metadata = match.group(1)
        self.assertRegex(metadata, r"(?m)^name:\s*motion-design-master\s*$")
        self.assertRegex(metadata, r"(?m)^description:\s*.+$")

    def test_skill_contains_operational_sections(self):
        skill = read_repo_file(".agents/skills/motion-design-master/SKILL.md")
        for heading in (
            "## Mission and ownership",
            "## Mandatory startup",
            "## Production workflow",
            "## Non-negotiable identity and delivery gates",
            "## Creative standard",
            "## Final report",
            "## Default delivery format",
        ):
            with self.subTest(section=heading):
                self.assertIn(heading, skill)

    def test_mandatory_production_rules_are_present(self):
        skill = read_repo_file(".agents/skills/motion-design-master/SKILL.md")
        checks = {
            "single accountable agent": "single end-to-end agent",
            "producer portrait": "approved producer portrait",
            "official brand logo": "official Mister Design logo",
            "social CTA": "Facebook and TikTok",
            "default aspect ratio": "9:16",
            "default resolution": "1080 × 1920",
            "blocked compliance": "BLOCKED",
        }
        for label, phrase in checks.items():
            with self.subTest(rule=label):
                self.assertIn(phrase.casefold(), skill.casefold())

    def test_relative_markdown_links_resolve(self):
        for relative_path in ENTRYPOINTS:
            source = ROOT / relative_path
            content = source.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", content):
                target = target.strip().split("#", 1)[0].split("?", 1)[0]
                if not target or target.startswith(("https://", "http://", "mailto:", "tel:")):
                    continue
                target_path = (source.parent / unquote(target)).resolve()
                with self.subTest(source=relative_path, target=target):
                    self.assertTrue(target_path.exists(), f"Broken relative link: {target}")

    def test_startup_documents_do_not_contain_literal_backslash_n(self):
        for relative_path in ("README.md", "PROMPT_DEMARRAGE_UNIQUE.md"):
            with self.subTest(path=relative_path):
                self.assertNotIn(r"\n", read_repo_file(relative_path))

    def test_mri_uses_one_canonical_base_branch(self):
        expected = "feature/master-motion-designer-evolution"
        for relative_path in (
            "AGENTS.md",
            "README.md",
            "MOTION_REFERENCE_INTELLIGENCE/README.md",
            "MOTION_REFERENCE_INTELLIGENCE/BRANCH_WORKFLOW.md",
            "MOTION_REFERENCE_INTELLIGENCE/MASTER_MRI_PROMPT.md",
            "MOTION_REFERENCE_INTELLIGENCE/QUALITY_CONTROL.md",
        ):
            with self.subTest(path=relative_path):
                content = read_repo_file(relative_path)
                self.assertIn(expected, content)
                self.assertNotRegex(
                    content,
                    r"(?im)(?:créée|créer|crée|base de travail)[^\n]{0,120}feature/master-motion-design-skill-v2",
                )

    def test_readme_points_to_canonical_rules_without_repeating_them(self):
        readme = read_repo_file("README.md")
        self.assertNotIn("## Exigences obligatoires à chaque production vidéo", readme)
        self.assertNotIn("## Social Growth System — règle générale", readme)
        self.assertIn("SOCIAL_CTA_MASTER_PROTOCOL.md", readme)
        self.assertIn("PRODUCER_IDENTITY_MANDATORY_PROTOCOL.md", readme)

    def test_reference_protocol_defers_identity_and_delivery_rules(self):
        reference = read_repo_file("REFERENCE_SYSTEM/REFERENCE_VIDEO_AND_PRODUCER_IDENTITY_PROTOCOL.md")
        self.assertNotIn("Cette capacité est facultative", reference)
        self.assertIn("PRODUCER_IDENTITY_MANDATORY_PROTOCOL.md", reference)
        self.assertIn("OFFICIAL_LOGO_AND_DEFAULT_FORMAT_PROTOCOL.md", reference)

    def test_hierarchy_declares_readme_as_navigation_only(self):
        hierarchy = read_repo_file("CORE_SYSTEM/INSTRUCTION_SOURCE_OF_TRUTH.md")
        self.assertIn("10. README.md", hierarchy)
        self.assertIn("documentation de navigation uniquement", hierarchy)

if __name__ == "__main__":
    unittest.main()
