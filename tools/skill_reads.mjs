// Input from the authorised connector. No token, network, disk or implicit execution.
// One instance per task, repository and access context. Do not retain across a handoff.
export function skillReader() {
  const repository = "esany/paleo-type";
  const prefix = ".agents/skills/";
  const oid = /^[0-9a-f]{40}$/;
  const pool = new Map();
  let generation = 0;

  // Bind the complete inventory before selecting files. The expected set comes from
  // the current catalogue and local owners, never from the observed tree alone.
  return function bind({ repo, commit, result, expected }) {
    const current = ++generation;
    // GET /repos/esany/paleo-type/git/trees/<commit>?recursive=1
    if (repo !== repository || typeof commit !== "string" || !oid.test(commit) ||
        result.url !== "https://api.github.com/repos/" + repo + "/git/trees/" + commit ||
        result.sha !== commit || result.truncated !== false || !Array.isArray(result.tree))
      throw Error("unverified tree");
    const files = new Map();
    const found = new Set();
    for (const { path, sha, type, mode, size } of result.tree) {
      if (!path.startsWith(prefix)) continue;
      if (type === "tree" && mode === "040000") continue;
      const name = path.slice(prefix.length).split("/")[0];
      if (!/^[a-z0-9-]+$/.test(name) || typeof sha !== "string" || !oid.test(sha) ||
          !Number.isSafeInteger(size) || size < 0 || type !== "blob" ||
          !["100644", "100755"].includes(mode) || files.has(path) ||
          path.split("/").some(part => ["", ".", ".."].includes(part)))
        throw Error("invalid skill path or blob: " + path);
      found.add(name);
      files.set(path, { sha, size });
    }
    if (!Array.isArray(expected)) throw Error("missing expected names");
    const names = new Set(expected);
    if (!names.size || names.size !== expected.length || names.size !== found.size)
      throw Error("inventory mismatch");
    for (const name of names) {
      for (const leaf of ["SKILL.md", "agents/openai.yaml"])
        if (!files.has(prefix + name + "/" + leaf)) throw Error("missing " + name + "/" + leaf);
    }

    // Only successful, exact full-file reads enter this task's memory. A live read
    // bypasses the pool. Return new provenance even if the bytes were reused.
    return async function read(path, fetchFull, { fresh = false } = {}) {
      if (current !== generation) throw Error("expired inventory");
      if (!files.has(path)) throw Error("outside inventory: " + path);
      const { sha, size } = files.get(path);
      if (path === prefix + "ask-matt/SKILL.md") fresh = true;
      const key = path + "@" + sha + ":" + size;
      const hit = !fresh && pool.has(key);
      if (!hit) {
        const pending = (async () => {
          const file = await fetchFull({ repository_full_name: repo, ref: commit, path });
          if (file.sha !== sha || typeof file.content !== "string" || !file.content ||
              file.truncated === true || file.git_lfs_pointer === true ||
              encodeURIComponent(file.content).replace(/%../g, "x").length !== size)
            throw Error("unverified file: " + path);
          return file.content;
        })();
        pool.set(key, pending);
        pending.catch(() => { if (pool.get(key) === pending) pool.delete(key); });
      }
      const pending = pool.get(key);
      const content = await pending;
      if (current !== generation || pending !== pool.get(key)) throw Error("expired read");
      return { repo, commit, path, sha, reused: hit, content };
    };
  };
}
