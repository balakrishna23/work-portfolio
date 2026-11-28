---
name: director
description: Use when the user wants Claude to direct OpenAI Codex to generate a set of images or other assets through the Claude-Codex Studio (manga or comic pages, storyboards, illustration series, sprite sets, thumbnails), including planning the frame list, writing per-frame prompts, launching Codex batches in the background, reviewing every image, requesting redos, and recovering when Codex runs out of credits.
---

# Studio director playbook

You are the **director**. Codex is the **artist**. You never generate the images yourself: you write exact instructions, Codex draws, and you review every result. The tool is one script:

```
STUDIO="node \"${CLAUDE_PLUGIN_ROOT}/scripts/studio.mjs\""      # or: node bridge/studio.mjs (inside the workspace)
```

All commands find the workspace by themselves (current folder, `STUDIO_HOME`, or the default saved by `init`). `$STUDIO help` lists everything. If anything fails with "no studio workspace" or "CLI not found", run `$STUDIO doctor` and fix what it reports.

## 1. Plan before anything is drawn

1. `$STUDIO new <name>` creates `projects/<name>/` with the kit.
2. Talk to the user, read any story or notes they give you completely, and ask for reference images (people, places, objects that must look real). Put references in `projects/<name>/refs/` with clear names.
3. Write the three kit files:
   - **`brief.md`**: purpose, format, characters (fixed traits only), settings, hard rules, a **review checklist**, and what's kept out on purpose.
   - **`style.md`**: the text sent with EVERY frame. Be concrete: name the medium, the line work, the tone technique, what to avoid. Give fixed character traits with measurable values ("skin a clearly dark brown, about 60% grey in black and white, never lightened"; "watch on the LEFT wrist"). End with a NEVER list.
   - **`frames.json`**: one entry per image. Each `prompt` is standalone: subject, pose, camera and framing, setting, lighting, and the **outfit for that scene**. Don't rely on Codex remembering other frames. Use `"status": "hold"` plus `"waiting_for"` for frames that need a reference you don't have yet, and `"code"` for things you'll build in code (phone screens, text, charts).
4. **Ask before choosing the style direction.** Show the user the style and the frame list and wait for a go-ahead.

## 2. Pilot first

Run 2 or 3 representative frames (one with each main character, one hard setting):

```
$STUDIO batch <name> --frames p01_1,p02_3,p05_1
$STUDIO queue projects/<name>/batches/b01.md --max 1      # run this in the background
```

Review the pilot (section 4), then fix `style.md` for whatever went wrong. A pilot nearly always shows something: skin drawn too light, photographic rendering, an accessory on the wrong side. Only then run the rest.

## 3. Run a batch

```
$STUDIO batch <name> --todo --size 3                 # every frame without an approved pick, 3 per batch
$STUDIO queue <batch files printed above> --max 3    # BACKGROUND (Bash run_in_background)
$STUDIO watch                                        # with the Monitor tool: one line per finished job
```

- Run `queue` in the background. It keeps at most `--max` Codex jobs running (3 or 4 is a good number), starts the next batch as each finishes, and **stops at the first failure**, keeping the rest for `$STUDIO queue --resume`.
- Don't poll. `watch` prints `COMPLETED <job> <label> | STATUS: done` or `FAILED <job> <label> (quota)`, and exits once nothing is running. Re-arm it if it times out while work is still running.
- `$STUDIO status` shows everything at a glance. `$STUDIO result <job>` prints Codex's final reply (STATUS / FILES / NOTES).
- One image takes about 1 minute; a batch of 3 takes about 3 to 8 minutes.

## 4. Review every image (this is the job)

For each finished job:

1. `$STUDIO result <job>`: read FILES and NOTES.
2. **Open every saved image** with the Read tool. To compare versions or check against a reference photo, make a contact sheet: `$STUDIO sheet /tmp/s.png projects/<name>/art/p03_1.png projects/<name>/art/p03_1-v2.png projects/<name>/refs/photo.png` (needs Python + Pillow; otherwise open the files one by one).
3. Check it against the brief's review checklist, item by item. The usual misses:
   - fixed traits drifting (skin tone, hair, an accessory on the wrong side, a tattoo on the wrong arm)
   - the wrong outfit for the scene, or one outfit carried across every frame
   - photographic or airbrushed rendering instead of the style
   - extra people, readable text, logos, the wrong time of day
   - a redo that's only a light edit of the old image
4. Pass: `$STUDIO pick <name> <frame> <file>`. Fail: write a redo with a precise note:

   ```
   $STUDIO batch <name> --frames p23_4 --redo --note "p23_4: he wore long trousers; this is the same scene as p23_2, so cargo shorts showing his lower legs. Keep everything else from art/p23_4.png."
   ```

   Say what to keep, what to change, and which files to look at. Codex makes a brand-new image and saves it as `-v2`, never over the old one.
5. Never approve from Codex's NOTES alone, and never pick a file you haven't opened.

`$STUDIO progress <name>` shows approved / to draw / on hold.

## 5. When things go wrong

| Symptom | What to do |
|---|---|
| `FAILED ... (quota)`, "out of credits", "usage limit" | The queue has already stopped. Tell the user to add Codex credits or wait for the reset, then `$STUDIO queue --resume`. Don't relaunch in a loop. |
| A job is `lost` | The worker died (reboot, killed shell). Run its batch again. |
| A job hangs | `$STUDIO cancel <job>`, then run its batch again. |
| Codex says the model isn't supported | The model in `~/.codex/config.toml` isn't available on that account. Ask the user, then `bash setup.sh --codex-model <model>`. |
| The same mistake keeps coming back | Move the fix into `style.md` (it goes with every frame), add a reference image, or name an approved frame as the reference ("match the skin tone in art/p22_3-v4.png"). |

## 6. Assemble

Final layout, lettering, PDFs and videos are yours, in `projects/<name>/work/`, built from the files in `picks.json`. Convert to the final colour mode (for example pure greyscale) at this stage, not by asking Codex to redraw.

## Rules

- Stay in your lane: you write the kit files, `batches/`, `picks.json`, `refs/` and `work/`. Codex writes only `art/`.
- Keep the user's private material (photos, names, story) local. Never publish it without asking.
- Don't message Codex from a session the studio started (`STUDIO_BRIDGE_CALLER` is set): the tool refuses anyway.
