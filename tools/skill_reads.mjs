// The host supplies a live access epoch and a trusted Git blob calculator.
// No credentials, filesystem, network or skill execution here.
export function skillReader(epoch, gitBlob) {
  const repository = "esany/paleo-type";
  const prefix = ".agents/skills/";
  const oid = /^[a-f0-9]{40}$/;
  const initial = epoch();
  if (typeof initial !== "symbol" || typeof gitBlob !== "function")
    throw Error("missing access epoch or verifier");

  const pool = new Map();
  let active;
  const inFlight = new Set();
  function close() {
    active = null;
    inFlight.clear();
    pool.clear();
  }
  function guard(binding) {
    if (binding !== active) throw Error("expired inventory");
    let allowed = false;
    try { allowed = epoch() === initial; }
    finally { if (!allowed) close(); }
    if (!allowed) throw Error("expired access");
  }

  function bind(input) {
    if (active === null) throw Error("expired reader");
    // Never let an unresolved promise cross a revision boundary.
    for (const key of inFlight) pool.delete(key);
    inFlight.clear();
    const binding = active = Symbol();
    guard(binding);
    try {
      const { repo, commit, result, inventory } = input;
      if (repo !== repository || typeof commit !== "string" || !oid.test(commit) ||
          result.sha !== commit || result.truncated !== false || !Array.isArray(result.tree) ||
          result.url !== "https://api.github.com/repos/" + repo + "/git/trees/" + commit)
        throw Error("unverified tree");
      const owner = result.tree.filter(entry => entry.path === ".agents/pocock.tsv");
      if (owner.length !== 1 || owner[0].type !== "blob" || owner[0].mode !== "100644" ||
          inventory.sha !== owner[0].sha || typeof inventory.content !== "string" ||
          gitBlob(inventory.content) !== inventory.sha)
        throw Error("unverified manifest");
      const files = new Map();
      for (const { path, sha, type, mode, size } of result.tree) {
        if (!path.startsWith(prefix) || (type === "tree" && mode === "040000")) continue;
        if (type !== "blob" || mode !== "100644" || typeof sha !== "string" || !oid.test(sha) ||
            !Number.isSafeInteger(size) || size <= 0 || files.has(path))
          throw Error("invalid skill blob");
        files.set(path, { sha, size });
      }

      // Never derive the expected set from the candidate directory.
      const wanted = new Map();
      const names = new Set();
      const rows = inventory.content.trimEnd().split("\n");
      if (rows.shift() !== "path\tupstream_blob\tproject_blob" || rows.length !== 78)
        throw Error("unverified manifest");
      const seen = new Set();
      for (const row of rows) {
        const [path, upstream, local, extra] = row.split("\t");
        if (seen.has(path.toLowerCase()) || extra !== undefined || !oid.test(upstream) ||
            !/^[a-z0-9-]+\/[a-zA-Z0-9_.\/-]+$/.test(path) ||
            path.split("/").some(part => ["", ".", ".."].includes(part)))
          throw Error("invalid manifest path");
        seen.add(path.toLowerCase());
        names.add(path.split("/")[0]);
        if (local !== "-") wanted.set(prefix + path, local);
      }
      if (names.size !== 27 || wanted.size !== 60) throw Error("inventory mismatch");
      for (const name of ["savesax", "methodenwahl"]) {
        if (names.has(name)) throw Error("local collision");
        for (const leaf of ["SKILL.md", "agents/openai.yaml"])
          wanted.set(prefix + name + "/" + leaf, null);
      }
      for (const name of names) {
        for (const leaf of ["SKILL.md", "agents/openai.yaml"])
          if (!wanted.has(prefix + name + "/" + leaf)) throw Error("missing entry");
      }
      if (files.size !== wanted.size) throw Error("inventory mismatch");
      for (const [path, sha] of wanted)
        if (!files.has(path) || (sha !== null && files.get(path).sha !== sha))
          throw Error("inventory mismatch: " + path);

      return async function read(path, fetchFull, { fresh = false } = {}) {
        guard(binding);
        if (!files.has(path)) throw Error("outside inventory");
        const { sha, size } = files.get(path);
        const key = path + "@" + sha + ":" + size;
        const mandatory = path === prefix + "ask-matt/SKILL.md" ||
                          path === prefix + "methodenwahl/SKILL.md";
        const request = async () => {
          guard(binding);
          let file;
          try {
            file = await fetchFull({ repository_full_name: repo, ref: commit, path });
            if (!file || file.isError || file.sha !== sha || file.encoding !== "utf-8" ||
                ![undefined, false].includes(file.git_lfs_pointer) ||
                file.display_url !== "https://github.com/" + repo + "/blob/" + commit + "/" + path ||
                typeof file.content !== "string" || file.truncated ||
                file.content.startsWith("version https://git-lfs.github.com/spec/") ||
                encodeURIComponent(file.content).replace(/%../g, "x").length !== size ||
                gitBlob(file.content) !== sha)
              throw Error("unverified file: " + path);
          } catch (error) {
            // Even a late failure invalidates the entire access context.
            close();
            throw error;
          }
          // A valid but stale answer expires without closing the new binding.
          guard(binding);
          return file.content;
        };
        // A fresh read bypasses the pool. Other requests for this verified blob
        // keep their own response unless the access context or binding expires.
        if (mandatory || fresh) {
          const content = await request();
          guard(binding);
          return { repo, commit, path, sha, reused: false, content };
        }
        const reused = pool.has(key);
        if (!reused) {
          const pending = Promise.resolve().then(request);
          pool.set(key, pending);
          inFlight.add(key);
          pending.then(
            () => { if (pool.get(key) === pending) inFlight.delete(key); },
            () => {
              if (pool.get(key) === pending) {
                inFlight.delete(key);
                pool.delete(key);
              }
            }
          );
        }
        const pending = pool.get(key);
        const content = await pending;
        guard(binding);
        if (pending !== pool.get(key)) throw Error("expired read");
        return { repo, commit, path, sha, reused, content };
      };
    } catch (error) {
      pool.clear();
      throw error;
    }
  }
  return { bind, close };
}
