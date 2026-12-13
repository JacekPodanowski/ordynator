// node --test skill_check.test.mjs — builds throwaway skills in the temp folder and checks each problem kind.
import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from "node:fs";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { checkSkill, LIMIT } from "./skill_check.mjs";

function skill(files) {
  const dir = mkdtempSync(join(tmpdir(), "skill-check-"));
  for (const [path, text] of Object.entries(files)) {
    mkdirSync(join(dir, path, ".."), { recursive: true });
    writeFileSync(join(dir, path), text);
  }
  return dir;
}

test("a clean skill has no problems, the frontmatter does not count", (t) => {
  const dir = skill({
    "SKILL.md": `---\nname: x\ndescription: ${"word ".repeat(500)}\n---\n# X\n${"w ".repeat(LIMIT - 20)}\nreference/a.md # a\n`,
    "reference/a.md": "# A\nplain detail, see the code.\n",
  });
  t.after(() => rmSync(dir, { recursive: true }));
  assert.deepEqual(checkSkill(dir), []);
});

test("each layout break is reported", (t) => {
  const dir = skill({
    "SKILL.md": `# X\n${"w ".repeat(LIMIT + 1)}\nreference/a.md reference/gone.md see skills/md/reference/doc.md\n`,
    "reference/a.md": "see b.md for more\n",
    "reference/b.md": "orphan\n",
    "reference/deep/c.md": "too deep\n",
  });
  t.after(() => rmSync(dir, { recursive: true }));
  const kinds = checkSkill(dir).map((p) => p.split(": ")[1].split(",")[0]).sort();
  assert.deepEqual(kinds, ["deep folder", "missing ref", "nested ref", "orphan ref", "over budget"]);
});
