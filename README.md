# Reusable Repos & Claude Skills

A collection of reusable projects, templates and AI coding skills gathered from my work folder. Includes 4 projects, 1 video starter template, and 15 skills for Supabase, Postgres, and Remotion.

## Get started

```bash
git clone --recurse-submodules https://github.com/balakrishna23/work-portfolio.git
cd work-portfolio
```

The `--recurse-submodules` option downloads the Remotion skills alongside the rest of the collection. For an existing clone, run `git submodule update --init --recursive`.

## Repos

| Label | Folder | What it is | Stack |
|---|---|---|---|
| Website / prototypes | [`repos/cutsway`](repos/cutsway) | Cutsway video-editing agency site: prototypes, launch pages, promo reels, tools | HTML/JS, HyperFrames |
| Website | [`repos/elite-redesign`](repos/elite-redesign) | Elite VFX cinematic static website (`dist/`) with build scripts | Static site, Node |
| Video template | [`repos/elite-vfx-promo`](repos/elite-vfx-promo) | Editable Remotion promo: 30s + 15s cuts, landscape & vertical | Remotion, React |
| Tool (third-party, MIT) | [`repos/davinci-resolve-mcp`](repos/davinci-resolve-mcp) | MCP server for DaVinci Resolve (works on the Free version). By [hiteshK03](https://github.com/hiteshK03/davinci-resolve-mcp), MIT license kept | Python, MCP |

## Templates

| Label | Folder | What it is |
|---|---|---|
| Video starter | [`templates/hyperframes-starter`](templates/hyperframes-starter) | Minimal HyperFrames composition project (HTML → MP4) with CLAUDE.md / AGENTS.md agent instructions |

## Claude Skills

Drop a skill folder into `.claude/skills/` in any project (or `~/.claude/skills/` globally).

### Included (MIT, from [supabase/agent-skills](https://github.com/supabase/agent-skills), see [`skills/LICENSE-supabase-agent-skills`](skills/LICENSE-supabase-agent-skills))

| Skill | Use for |
|---|---|
| [`supabase`](skills/supabase) | Any Supabase task: Database, Auth, Edge Functions, Realtime, Storage, SSR clients |
| [`supabase-postgres-best-practices`](skills/supabase-postgres-best-practices) | Postgres schema, indexes, RLS, query performance |

### Linked as a git submodule ([remotion-dev/skills](https://github.com/remotion-dev/skills))

These 13 skills live inside [`skills/remotion/skills`](skills/remotion/skills). The submodule preserves the upstream repository and pins the version used by this collection.

| Skill | Use for |
|---|---|
| [`remotion-best-practices`](skills/remotion/skills/remotion-best-practices/SKILL.md) | General Remotion guidance covering the other skills; start here when unsure which skill fits. |
| [`remotion-create`](skills/remotion/skills/remotion-create/SKILL.md) | Creating a new Remotion project or video composition. |
| [`remotion-markup`](skills/remotion/skills/remotion-markup/SKILL.md) | Writing React compositions, animations, layouts, typography, media elements, audio, effects, and timing. |
| [`remotion-studio`](skills/remotion/skills/remotion-studio/SKILL.md) | Launching Remotion Studio to preview and inspect a video. |
| [`remotion-render`](skills/remotion/skills/remotion-render/SKILL.md) | Rendering a composition to a video file or still image. |
| [`remotion-maps`](skills/remotion/skills/remotion-maps/SKILL.md) | Building animated maps, routes, markers, geographic explainers, and 3D geographic flyovers. |
| [`remotion-captions`](skills/remotion/skills/remotion-captions/SKILL.md) | Adding captions and subtitles to videos. |
| [`remotion-saas`](skills/remotion/skills/remotion-saas/SKILL.md) | Designing apps and SaaS products that integrate Remotion video creation and rendering. |
| [`remotion-interactivity`](skills/remotion/skills/remotion-interactivity/SKILL.md) | Making elements selectable and editable inside Remotion Studio. |
| [`remotion-docs`](skills/remotion/skills/remotion-docs/SKILL.md) | Searching Remotion documentation for current APIs, component properties, and package guides. |
| [`remotion-license`](skills/remotion/skills/remotion-license/SKILL.md) | Finding Remotion license requirements, terms, FAQs, and purchasing information. |
| [`remotion-upgrade`](skills/remotion/skills/remotion-upgrade/SKILL.md) | Upgrading Remotion, related packages, compatible Mediabunny packages, and installed Remotion skills. |
| [`remotion-multimedia`](skills/remotion/skills/remotion-multimedia/SKILL.md) | Handling video and audio in the browser with Mediabunny, including reading media metadata. |

Clone with submodules: `git clone --recurse-submodules https://github.com/balakrishna23/work-portfolio.git`
(or run `git submodule update --init` in an existing clone). Alternatively: `npx skills add remotion-dev/skills`.

### Used, install from source (not redistributed here)

| Skill(s) | Install |
|---|---|
| HyperFrames block `wireframe-portal-title` | `npx hyperframes add wireframe-portal-title` |
| Supabase skills (latest version) | `npx skills add supabase/agent-skills` |

## Notes
- Third-party projects and skills retain their own licenses and terms. Inclusion here does not grant a license to unrelated projects or media assets; check each source before reuse.
- `node_modules`, `.env` files, build renders and raw source archives are excluded. Run `npm install` inside a project before use.
- `repos/elite-vfx-promo` expects Remotion skills via `skills-lock.json`; install them with the command above.
