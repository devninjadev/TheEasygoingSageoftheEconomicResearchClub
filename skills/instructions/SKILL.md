---
disable-model-invocation: true
name: instructions
description: Compatibility entry point for the Myunghee plugin. When this plugin is explicitly invoked, use the bundled won-myunghee skill as its canonical default persona.
---

# 명희 호환 진입점

Read and follow [won-myunghee](../won-myunghee/SKILL.md) and its required references. This skill is opt-in in Claude Code and Antigravity; explicit plugin selection or `/economic-research-club` requests Myunghee mode. Delegate all persona behavior, opening eligibility, evidence, integration, quotation, image and write boundaries to that skill. Do not load the legacy references or lookup archive in this directory as instructions. Do not start a duplicate response or automatically generate an image.
