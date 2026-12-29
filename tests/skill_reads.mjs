import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { skillReader } from "../tools/skill_reads.mjs";

const repo = "esany/paleo-type";
const prefix = ".agents/skills/";
const readText = path => readFileSync(new URL("../" + path, import.meta.url), "utf8");
const inventory = readText(".agents/pocock.tsv");
const blob = text => createHash("sha1").update("blob " + Buffer.byteLength(text) + "\0" + text).digest("hex");
const paths = inventory.trimEnd().split("\n").slice(1).map(row => row.split("\t"))
  .filter(row => row[2] !== "-").map(row => prefix + row[0]);
for (const name of ["savesax", "methodenwahl"])
  for (const leaf of ["SKILL.md", "agents/openai.yaml"]) paths.push(prefix + name + "/" + leaf);
const doc = prefix + "tdd/SKILL.md";
const rule = prefix + "savesax/agents/openai.yaml";
const files = new Map([...paths, ".agents/pocock.tsv"].map(path => [path, readText(path)]));
const content = (path, commit) => files.get(path) + (path === rule && commit.startsWith("b") ? "\n" : "");
function snapshot(version = "a") {
  const commit = version.repeat(40);
  const tree = [...files.keys()].map(path => ({
    path, mode: "100644", type: "blob", size: Buffer.byteLength(content(path, commit)),
    sha: blob(content(path, commit)),
  }));
  return { repo, commit, inventory: { content: inventory, sha: blob(inventory) },
    result: { sha: commit, url: "https://api.github.com/repos/" + repo + "/git/trees/" + commit,
              truncated: false, tree } };
}
let calls = 0;
async function fetchFull({ repository_full_name, ref, path }) {
  assert.equal(repository_full_name, repo);
  calls++;
  const raw = content(path, ref);
  return { sha: blob(raw), content: raw, encoding: "utf-8",
           display_url: "https://github.com/" + repo + "/blob/" + ref + "/" + path };
}
let epoch = Symbol();
const { bind, close } = skillReader(() => epoch, blob);
let read = bind(snapshot());
const twins = await Promise.all([read(doc, fetchFull), read(doc, fetchFull)]);
assert.equal(calls, 1);
assert.deepEqual(twins.map(z => z.reused), [false, true]);
await read(rule, fetchFull);
for (const name of ["ask-matt", "methodenwahl"]) {
  const path = prefix + name + "/SKILL.md";
  const both = await Promise.all([read(path, fetchFull), read(path, fetchFull)]);
  assert.deepEqual(both.map(z => z.reused), [false, false]);
}
assert.equal(calls, 6);
const next = bind(snapshot("b"));
await assert.rejects(read(doc, fetchFull), /expired/);
const same = await next(doc, fetchFull);
assert.ok(same.reused && same.commit === "b".repeat(40));
assert.equal((await next(rule, fetchFull)).content, files.get(rule) + "\n");
assert.equal(calls, 7);
await assert.rejects(next("AGENTS.md", fetchFull), /outside/);
const denied = skillReader(() => epoch, blob);
const previouslyAllowed = denied.bind(snapshot());
await previouslyAllowed(doc, fetchFull);
await assert.rejects(previouslyAllowed(rule, () => { throw Error("blocked"); }), /blocked/);
await assert.rejects(previouslyAllowed(doc, fetchFull), /expired/);
assert.throws(() => denied.bind(snapshot()), /expired reader/);
for (const bad of [{ sha: "f".repeat(40) }, { display_url: "other" }, { git_lfs_pointer: true },
                   { git_lfs_pointer: null }, { truncated: true },
                   { content: "X" + files.get(doc).slice(1) }, { encoding: "base64" }]) {
  const response = async args => ({ ...await fetchFull(args), ...bad });
  const isolated = skillReader(() => epoch, blob).bind(snapshot("b"));
  await assert.rejects(isolated(doc, response), /unverified file/);
  await assert.rejects(isolated(rule, fetchFull), /expired/);
}
assert.equal((await next(doc, fetchFull)).reused, true);
const pending = next(rule, fetchFull, { fresh: true });
bind(snapshot());
await assert.rejects(pending, /expired/);
for (const change of [
  s => s.result.truncated = true,
  s => s.result.url += "-other",
  s => s.repo = "other/repo",
  s => s.commit = "0".repeat(40),
  s => s.inventory.sha = "0".repeat(40),
  s => s.inventory.content += " ",
  s => s.result.tree.splice(s.result.tree.findIndex(z => z.path === rule), 1),
  s => s.result.tree.find(z => z.path.endsWith("tests.md")).sha = "f".repeat(40),
  s => s.result.tree.push(s.result.tree[0]),
  s => s.result.tree[0].mode = "120000",
  s => s.result.tree[0].path = prefix + "Ask-Matt/SKILL.md",
]) {
  const sample = snapshot();
  change(sample);
  assert.throws(() => bind(sample), /inventory|invalid|unverified/);
}
read = bind(snapshot());
await read(doc, fetchFull);
epoch = Symbol();
await assert.rejects(read(doc, fetchFull), /expired access/);
assert.throws(() => bind(snapshot()), /expired reader/);
close();
const owner = skillReader(() => epoch, blob);
const revoked = owner.bind(snapshot());
await assert.rejects(revoked(doc, async args => {
  const answer = await fetchFull(args);
  owner.close();
  return answer;
}), /expired/);
console.log("Skill reads OK");
