---
name: learn
description: Update project AGENTS.md with strategic knowledge discovered during this session — or an established personal/local notes destination when the discovery is per-developer/per-checkout. Defers to any project- or user-defined memory-placement guidance instead of overriding it. Use when user says "learn", "save knowledge", "update AGENTS.md", "capture learnings", or at end of significant work sessions.
---

# Learn

Review the current conversation history and identify strategic, reusable project knowledge that should be captured in the project AGENTS.md file. Route genuinely personal or environment-specific discoveries to an established personal/local notes destination when one exists.

## Analysis Process

1. **Review Session History**
   - Examine all files read and modified during this session
   - Identify patterns discovered while working on tasks
   - Note architectural insights gained from exploring the codebase

2. **Extract Strategic Knowledge**
   - Filter out tactical details (bug fixes, specific implementations)
   - Focus on reusable patterns and project structure
   - Identify conventions and architectural decisions

3. **Categorize Findings**
   - Project architecture and structure
   - Data flow patterns
   - External service integrations
   - Project-specific conventions
   - Key dependencies and their purposes
   - Configuration patterns
   - Testing strategies
   - Build and deployment processes
   - Operational knowledge (debugging, DevOps)

## Destinations

This skill writes to project guidance that OpenCode discovers, or to an established personal/local destination:

- **`AGENTS.md`** (project guidance, committed, team-shared) — the default destination. Use for architecture, conventions, integration patterns, and any other knowledge useful to the whole team. Read applicable guidance first.
- **Established personal/local notes** — used only when a destination already exists and the discovery describes per-developer/per-checkout state — not just *mentions* something personal, but the knowledge itself is meaningful only to the current developer on this machine. Examples: a tool-loading workaround that depends on this developer's interpreter / runtime setup, a personal alias, a per-checkout env override. The destination must already be an `AGENTS.md` or a file matched by OpenCode's `instructions` configuration, so OpenCode actually loads it; otherwise writing there changes nothing. Verify its tracking/ignore state before treating it as private. If no destination is established, ask where to save the personal discovery or present it without saving. Do not invent `AGENTS.local.md`.

  **Counter-example:** *"We keep credentials in `~/.aws/credentials`"* mentions a user-home path but describes a team-wide convention — the path is illustrative, not per-developer state. Such notes belong in project AGENTS.md. When in doubt about whether a discovery is genuinely personal, default to project AGENTS.md.

This skill never writes to the user's global `AGENTS.md` under OpenCode's configuration directory (`OPENCODE_CONFIG_DIR`, or `XDG_CONFIG_HOME/opencode`, or `~/.config/opencode`) — only reads it to avoid duplicating cross-project knowledge.

**Default for ambiguous cases: project AGENTS.md.** Leaking personal config into a committed file is a loud error that reviewers catch quickly; hiding project-wide knowledge in a gitignored personal file is a silent error that rots over time.

## What Qualifies

**INCLUDE** - Strategic discoveries from this session:
- Architectural patterns uncovered while working
- Project structure insights gained from navigation
- Conventions noticed across multiple files
- Integration patterns discovered
- Configuration approaches identified
- Testing strategies observed
- Build/deployment processes encountered
- Performance optimizations found
- Security implementations discovered
- Operational knowledge:
  - Database locations and connection details per environment
  - Useful queries discovered during debugging
  - Testing procedures and verification steps
  - Deployment workflows and commands
  - Log locations and monitoring endpoints
  - Environment-specific quirks and gotchas

**EXCLUDE** - Session-specific tactical work:
- The specific bug we fixed
- The particular feature we implemented
- Temporary workarounds we used
- One-off code changes
- TODO items we encountered
- Historical context about changes

## Decision Criteria

Ask yourself for each discovery:
- "Will this help understand the project in 6 months?"
- "Is this a pattern that appears multiple times?"
- "Does this represent a project-wide convention?"
- "Would knowing this speed up future development?"
- "Would this save debugging time in the future?" (for operational knowledge)

## Workflow

### 1. Check for Existing Memory-Placement Guidance
Before applying the routing rules below, scan the `AGENTS.md` files that apply to this workspace (the global file and files from the workspace toward the project root), any nested `AGENTS.md` files relevant to the areas this session touched, any `instructions` entries configured in OpenCode config files (`opencode.json(c)` or `.opencode/opencode.json(c)`, global or project), and the user's global `AGENTS.md` under OpenCode's configuration directory for documented memory-placement guidance — for example, a placement decision tree, an instruction to use a project-specific triage command, or specific destinations beyond `AGENTS.md`. An `instructions` entry can be a relative path, a glob, an absolute or `~/` path, or an HTTP(S) URL. If such guidance exists, defer to it: follow the documented workflow or place each discovery according to its rules instead of using this skill's defaults. The remaining steps apply only when no such guidance is found.

### 2. Check Existing Memory Content
Read the current content of project `AGENTS.md`, the established personal/local notes (if present), and the user's global `AGENTS.md` under OpenCode's configuration directory to avoid duplication — including cross-project entries already captured in user guidance.

### 3. Early Exit if Nothing Found
If no new strategic knowledge was discovered during this session:
- Report "no new strategic knowledge to capture"
- Do NOT ask for user input
- End the skill execution

### 4. Classify Each Discovery
For each discovery, determine its destination per the [Destinations](#destinations) rules: default to project AGENTS.md, and route to established personal/local notes only when both destination-exists and personal-content criteria are met (and the counter-example caveat doesn't apply).

### 5. New Knowledge to Add
Present discovered knowledge formatted for the chosen destination, tagging each block with its inferred file:
```markdown
## [Section Name] → project AGENTS.md
- Discovery 1
- Discovery 2
```

### 6. User Confirmation with the `question` Tool

**CRITICAL**: Use the `question` tool for granular selection of what to save (if this client cannot present it, ask in conversation and wait). If the user already selected exactly what to save and where, carry out that selection without asking again.

Build options dynamically based on discoveries:
- First option: "All knowledge" - save everything to its inferred destination
- Last option before custom: "None" - skip saving entirely
- Middle options: Individual knowledge items (up to 2-3 most significant), each labelled with its inferred destination
- User can always type custom selection via "Other"

Example with 3 discoveries (2 project, 1 personal):
```yaml
question: "Which knowledge should I save?"
options:
  - label: "All (3 items)"
    description: "Save all discovered patterns to their inferred destinations"
  - label: "Service discovery pattern → project AGENTS.md"
    description: "Project-wide convention for how modules find each other"
  - label: "Local toolchain variant → personal notes"
    description: "Per-checkout build runner override (only relevant on this machine)"
  - label: "None"
    description: "Skip saving, nothing worth keeping"
```

Example with 1 discovery:
```yaml
question: "Save this knowledge?"
options:
  - label: "Yes → project AGENTS.md"
    description: "Save: [brief description of the discovery]"
  - label: "No"
    description: "Skip saving"
```

After user selection:
- "All" -> save everything to its inferred destination
- "None" -> end without saving
- Specific item -> save only that item, to the inferred destination shown in the label
- "Other" -> user types custom selection of **which discoveries** to save (comma-separated item names). Destinations follow the labels shown — `"Other"` does NOT redirect a destination to an arbitrary path. To override a routing decision, the user should decline the auto-classification, edit the destination file manually, or re-invoke the skill with explicit instructions.

## Important Guidelines
- Only capture genuinely new discoveries from this session
- Don't duplicate existing project AGENTS.md, personal/local notes, or global OpenCode guidance
- Focus on patterns observed, not specific code written
- Keep descriptions concise and actionable
- Use the `question` tool for confirmation, not plain text questions; if the widget cannot represent every discovery, split the selection across successive questions or numbered conversation
- If no knowledge found, exit early without asking
- **Defer to project- or user-level memory-placement guidance discovered in step 1** — do not override existing conventions with this skill's defaults
