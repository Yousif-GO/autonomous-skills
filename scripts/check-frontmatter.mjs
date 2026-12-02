#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const pluginPath = path.join(root, ".claude-plugin", "plugin.json");
const plugin = JSON.parse(fs.readFileSync(pluginPath, "utf8"));

const skillDirs = [];
function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(full);
    } else if (entry.name === "SKILL.md") {
      skillDirs.push(path.dirname(full));
    }
  }
}
walk(path.join(root, "skills"));

let errors = 0;
const foundRelPaths = new Set();

for (const dir of skillDirs.sort()) {
  const rel = "./" + path.relative(root, dir).replace(/\\/g, "/");
  foundRelPaths.add(rel);
  const content = fs.readFileSync(path.join(dir, "SKILL.md"), "utf8");
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) {
    console.error(`ERROR: Missing YAML frontmatter in ${rel}/SKILL.md`);
    errors++;
    continue;
  }
  const fm = match[1];
  const nameMatch = fm.match(/^name:\s*([a-z0-9_-]+)\s*$/m);
  const descMatch = fm.match(/^description:\s*(.+)/m);
  if (!nameMatch) {
    console.error(`ERROR: Missing or invalid 'name' in ${rel}/SKILL.md`);
    errors++;
  } else {
    const folderName = path.basename(dir);
    if (nameMatch[1] !== folderName) {
      console.error(`ERROR: Frontmatter name '${nameMatch[1]}' !== folder '${folderName}' in ${rel}`);
      errors++;
    }
  }
  if (!descMatch) {
    console.error(`ERROR: Missing 'description' in ${rel}/SKILL.md`);
    errors++;
  }
}

for (const declared of plugin.skills) {
  if (!foundRelPaths.has(declared)) {
    console.error(`ERROR: plugin.json lists '${declared}' but no SKILL.md was found there`);
    errors++;
  }
}
for (const found of foundRelPaths) {
  if (!plugin.skills.includes(found)) {
    console.error(`ERROR: Found '${found}/SKILL.md' not registered in .claude-plugin/plugin.json`);
    errors++;
  }
}

if (errors > 0) {
  console.error(`\nFrontmatter validation FAILED with ${errors} error(s).`);
  process.exit(1);
}
console.log(`OK: Validated ${foundRelPaths.size} skills and .claude-plugin/plugin.json cleanly.`);
