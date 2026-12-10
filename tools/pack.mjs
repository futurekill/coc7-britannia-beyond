// Compile every pack's _source into its LevelDB folder. Close Foundry first (LevelDB locks).
// Usage: npm i @foundryvtt/foundryvtt-cli in a folder outside the repo, then
//        FVTT_CLI=<that folder> node tools/pack.mjs <britanniaModuleDir>
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const cli = path.join(process.env.FVTT_CLI ?? "", "node_modules/@foundryvtt/foundryvtt-cli/index.mjs");
const { compilePack } = await import(pathToFileURL(cli).href);
const mod = process.argv[2]; const m = JSON.parse(fs.readFileSync(path.join(mod, "module.json")));
for (const p of m.packs) {
  const dir = path.join(mod, p.path);
  for (const f of fs.readdirSync(dir)) if (f !== "_source") fs.rmSync(path.join(dir, f), { recursive: true });
  await compilePack(path.join(dir, "_source"), dir, { log: false, recursive: true });
  console.log("ok", p.name);
}
