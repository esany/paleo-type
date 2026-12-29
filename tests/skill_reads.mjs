import { skillReader } from "../tools/skill_reads.mjs";

function check(valid) {
  if (!valid) throw Error("skill read regression");
}
async function rejects(action, message) {
  try { await action(); }
  catch (error) { check(error.message.includes(message)); return; }
  throw Error("expected rejection: " + message);
}

const repo = "esany/paleo-type";
const doc = ".agents/skills/tdd/SKILL.md";
const rule = ".agents/skills/tdd/agents/openai.yaml";
const router = ".agents/skills/ask-matt/SKILL.md";
const files = [doc, rule, router, router.replace("SKILL.md", "agents/openai.yaml")];
const snapshot = (v, commit = v.repeat(40)) => ({
  repo, commit, expected: ["tdd", "ask-matt"],
  result: {
    sha: commit, url: "https://api.github.com/repos/" + repo + "/git/trees/" + commit,
    truncated: false,
    tree: files.map((path, i) => ({
      path, mode: "100644", type: "blob", size: 2,
      sha: (path === rule ? v : String(i)).repeat(40),
    })),
  },
});
let calls = 0;
async function fetchFull({ repository_full_name, ref, path }) {
  check(repository_full_name === repo);
  calls++;
  const { sha } = snapshot(ref[0]).result.tree.find(file => file.path === path);
  return { sha, content: sha[0] === "b" ? "B!" : "ä" };
}

const bind = skillReader();
const read = bind(snapshot("a"));
const twins = await Promise.all([read(doc, fetchFull), read(doc, fetchFull)]);
check(calls === 1 && twins[1].reused && twins[0].content === twins[1].content);
await read(rule, fetchFull);
await read(router, fetchFull);
await read(router, fetchFull);
check(calls === 4);
const next = bind(snapshot("b"));
const same = await next(doc, fetchFull);
check(same.reused && same.commit === "b".repeat(40));
check((await next(rule, fetchFull)).content === "B!" && calls === 5);
await rejects(() => read(doc, fetchFull), "expired");
await rejects(() => next("AGENTS.md", fetchFull), "outside");
const failed = async () => { throw Error("blocked"); };
await rejects(() => next(doc, failed, { fresh: true }), "blocked");
for (const bad of [{ sha: "f".repeat(40) }, { content: "x" }, { git_lfs_pointer: true }]) {
  const response = async args => ({ ...await fetchFull(args), ...bad });
  await rejects(() => next(doc, response), "unverified file");
}
check(!(await next(doc, fetchFull)).reused);
const pending = next(rule, fetchFull, { fresh: true });
bind(snapshot("a"));
await rejects(() => pending, "expired");

for (const [change, message] of [
  [s => s.result.truncated = true, "unverified tree"],
  [s => s.result.url += "-other", "unverified tree"],
  [s => s.commit = "0".repeat(40), "unverified tree"],
  [s => s.repo = "other/repo", "unverified tree"],
  [s => s.expected.push("local"), "inventory"],
  [s => s.result.tree.splice(1, 1), "missing"],
  [s => s.result.tree.push(s.result.tree[0]), "invalid"],
  [s => s.result.tree[0].mode = "120000", "invalid"],
]) {
  const s = snapshot("a");
  change(s);
  await rejects(() => bind(s), message);
}
console.log("Skill reads OK");
