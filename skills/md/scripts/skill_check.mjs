#!/usr/bin/env node
// Checks every skill against the layout in ../reference/skill.md and prints one line per problem:
//   over budget   SKILL.md body (after the frontmatter) over LIMIT words
//   missing ref   SKILL.md names reference/x.md, which does not exist
//   orphan ref    a file in reference/ that SKILL.md never names (by path or file name)
//   nested ref    a reference names another reference (references stay one level deep)
//   deep folder   a folder inside reference/
// Then one note (not a problem): skills with no development place (`## Developing this skill` or
// reference/development.md), added when each is next changed.
// Usage: node skill_check.mjs [skill or skills folder ...]   (default: ~/.claude/skills + ./.claude/skills)
// Exit 0 when clean, 1 when any problem is listed.
import { readdirSync, readFileSync, existsSync, statSync } from "node:fs";
import { join, basename, resolve } from "node:path";
import { homedir } from "node:os";
import { fileURLToPath } from "node:url";

export const LIMIT = 650; // target: a ~300-word card, ~600 for whole-session skills; 650 is the hard line
const SKIP = new Set(["synced"]); // the claude.ai sync bucket, not ours to shape

const words = (s) => (s.match(/\S+/g) || []).length;
const body = (s) => s.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, "");
// "reference/x.md" not preceded by a path ("skills/md/reference/doc.md" points at another skill)
const REF_RE = /(?<![\w./-])reference\/([\w.-]+\.md)/g;

export function checkSkill(dir) {
  const problems = [];
  const name = basename(resolve(dir));
  const skillMd = join(dir, "SKILL.md");
  if (!existsSync(skillMd)) return problems;
  const text = readFileSync(skillMd, "utf8");
  const n = words(body(text));
  if (n > LIMIT) problems.push(`${name}: over budget, ${n} words (limit ${LIMIT})`);

  const refDir = join(dir, "reference");
  const refs = existsSync(refDir) ? readdirSync(refDir) : [];
  for (const m of text.matchAll(REF_RE))
    if (!refs.includes(m[1])) problems.push(`${name}: missing ref, SKILL.md names reference/${m[1]}`);

  for (const f of refs) {
    const p = join(refDir, f);
    if (statSync(p).isDirectory()) { problems.push(`${name}: deep folder, reference/${f}/`); continue; }
    if (!text.includes(f)) problems.push(`${name}: orphan ref, reference/${f} is not named in SKILL.md`);
    const own = readFileSync(p, "utf8");
    for (const other of refs)
      if (other !== f && other.endsWith(".md") && new RegExp(`(^|[^\\w-])${other.replace(/\./g, "\\.")}`).test(own))
        problems.push(`${name}: nested ref, reference/${f} names ${other}`);
  }
  return problems;
}

export const hasDevPlace = (dir) =>
  existsSync(join(dir, "reference", "development.md")) ||
  /^## Developing this skill\b/m.test(readFileSync(join(dir, "SKILL.md"), "utf8"));

function skillDirs(arg) {
  if (existsSync(join(arg, "SKILL.md"))) return [arg];
  return readdirSync(arg)
    .filter((d) => !SKIP.has(d) && existsSync(join(arg, d, "SKILL.md")))
    .map((d) => join(arg, d));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  const roots = args.length
    ? args
    : [join(homedir(), ".claude", "skills"), join(process.cwd(), ".claude", "skills")].filter(existsSync);
  const dirs = roots.flatMap(skillDirs);
  const problems = dirs.flatMap(checkSkill);
  for (const p of problems) console.log(p);
  const noDev = dirs.filter((d) => existsSync(join(d, "SKILL.md")) && !hasDevPlace(d)).map((d) => basename(resolve(d)));
  if (noDev.length) console.log(`note: no development place yet (add when next changed): ${noDev.join(", ")}`);
  console.log(problems.length ? `${problems.length} problems in ${dirs.length} skills` : `clean: ${dirs.length} skills`);
  process.exit(problems.length ? 1 : 0);
}
