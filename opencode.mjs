import { readdir, readFile } from "node:fs/promises"
import { join } from "node:path"
import { fileURLToPath } from "node:url"
import { parse } from "yaml"

const root = fileURLToPath(new URL("./skills/", import.meta.url))

async function load(id) {
  const path = join(root, id, "SKILL.md")
  const text = await readFile(path, "utf8")
  const header = /^---\r?\n([\s\S]*?)\r?\n---\r?\n/.exec(text)
  if (!header) throw new Error(`${path}: missing frontmatter`)
  const meta = parse(header[1])
  if (meta.name !== id || !meta.description) throw new Error(`${path}: invalid skill metadata`)
  return {
    id,
    name: meta.name,
    description: meta.description,
    autoinvoke: meta.metadata?.["opencode/autoinvoke"] ?? !meta["disable-model-invocation"],
    path,
    content: text.slice(header[0].length).trim(),
  }
}

export default {
  id: "vv-skills",
  async setup(ctx) {
    const entries = await readdir(root, { withFileTypes: true })
    const skills = await Promise.all(entries
      .filter(entry => entry.isDirectory() && entry.name.startsWith("vv-"))
      .map(entry => load(entry.name)))
    await ctx.skill.transform(editor => {
      for (const skill of skills) {
        // A project or user may already provide a customized copy.
        if (!editor.get(skill.id)) editor.add(skill)
      }
    })
  },
}
