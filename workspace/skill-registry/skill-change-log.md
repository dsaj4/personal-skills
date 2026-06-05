# Skill Change Log

## 2026-06-03 23:51:41 - create global skill registry control

- Request: Count skills installed across this machine and create a global skill that agents must use to register project-level installs, global installs, skill creation, updates, migrations, deletions, and audits.
- Source: Local authoring based on current skill-creator guidance.
- Destination: `C:\Users\Administrator\.codex\skills\skill-registry-control`
- Scope: Global.
- Vetting: Local skill, no external code. Includes one PowerShell inventory scanner.
- Pre-check: `C:\Users\Administrator\.codex\skills\skill-registry-control` did not exist.
- Action: Created `SKILL.md`, `scripts/scan_skills.ps1`, and `agents/openai.yaml`.
- Post-scan: `skill-inventory-20260603-235141` generated. Total `SKILL.md`: 1877. Global: 76. Project/local: 1801. Unique names: 1748.
- Notes: Active scan excludes `.git`, `node_modules`, `vendor`, `tmp`, `output`, `workspace/migration-backups`, and `backups`.

## 2026-06-04 11:21:27 - install global GSAP skills

- Request: Install `gsap-skill` globally.
- Source: Official GreenSock repository `https://github.com/greensock/gsap-skills`.
- Destination: `C:\Users\Administrator\.codex\skills`
- Scope: Global.
- Vetting: Basic source and keyword review. Source is official GreenSock/GSAP. No install scripts, credential reads, or high-risk operations found in installed skill modules. Mentions of `.npmrc` and auth tokens are guidance saying they are not needed.
- Pre-check: No existing `gsap-skill`, `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, or `gsap-utils` directories in global roots.
- Action: Installed official modules `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, and `gsap-utils`; created local router skill `gsap-skill`.
- Post-scan: `skill-inventory-20260604-112127` generated. Total `SKILL.md`: 1886. Global: 85. Project/local: 1801. Unique names: 1757.
- Notes: Temporary clone `E:\Project\personal-skills\workspace\tmp-gsap-skills-20260604` was removed before final scan.

## 2026-06-04 20:01:22 - install OpenClaw project package

- Request: Install OpenClaw at project level in `E:\Project\personal-agents`.
- Source: npm package `openclaw@2026.6.1`.
- Destination: `E:\Project\personal-agents`.
- Scope: Project-local npm dependency.
- Vetting: Official docs checked for current install flow; npm metadata/version queried before install.
- Pre-check: `E:\Project\personal-agents` had no `package.json`, `package-lock.json`, `.openclaw`, or `.codex\skills`; no `openclaw` command was available on PATH.
- Action: Created `package.json`; installed `openclaw@2026.6.1` as a project-local dev dependency; added `npm run openclaw` script; created `.gitignore` for `node_modules/` and local env files; generated `package-lock.json`.
- Post-scan: `skill-inventory-20260604-200122` generated. Total `SKILL.md`: 1886. Global: 85. Project/local: 1801. Unique names: 1757.
- Notes: PowerShell execution policy blocks `npm.ps1`, so commands use `npm.cmd`. Local verification succeeded with `npm.cmd run openclaw -- --version`; `openclaw doctor` runs but reports Gateway/onboarding credentials and service are not configured, which was intentionally not changed for a project-local package install.

## 2026-06-05 13:30:08 - create global KeePassXC local secrets skill

- Request: Create a global skill so future agents know how to call local KeePassXC-stored API keys/passwords on this machine.
- Source: Local authoring from current KeePassXC setup and imported `ai-secrets.kdbx` workflow.
- Destination: `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets`
- Scope: Global.
- Vetting: Local skill, no external code. The skill will contain no secret values and no stored master password.
- Pre-check: `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets` did not exist in the active global skill inventory.
- Action: Created `SKILL.md` and `scripts/get-keepassxc-secret.ps1`.
- Post-scan: `skill-inventory-20260605-133203` generated. Total `SKILL.md`: 1887. Global: 86. Project/local: 1801. Unique names: 1758.
- Notes: KeePassXC database path is `C:\Users\Administrator\.secrets\ai-secrets.kdbx`; current known entries are `ai/deepseek` and `ai/openrouter`. New skill was confirmed in `skill-inventory-latest.md`.

## 2026-06-05 14:15:27 - update KeePassXC local secrets stable project loading

- Request: Explain how local projects can read KeePassXC secrets stably without repeated password prompts.
- Source: Local authoring based on existing KeePassXC database and `keepassxc-local-secrets` skill.
- Destination: `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets`; helper scripts under `C:\Users\Administrator\.secrets`.
- Scope: Global skill update plus local helper scripts.
- Vetting: Local scripts only. No secret literals or stored master password.
- Pre-check: `keepassxc-local-secrets` already existed globally.
- Action: Added `C:\Users\Administrator\.secrets\load-ai-secrets.ps1` and `C:\Users\Administrator\.secrets\run-with-ai-secrets.ps1`; updated the global skill to document these stable entry points.
- Post-scan: `skill-inventory-20260605-141633` generated. Total `SKILL.md`: 1887. Global: 86. Project/local: 1801. Unique names: 1758.
- Notes: Loader sets process-scoped `DEEPSEEK_API_KEY` and `OPENROUTER_API_KEY`; launcher injects secrets into one child command. Static scan found no common API key literals in the helper scripts or skill files.

## 2026-06-05 14:16:33 - add KeePassXC local secret broker

- Request: Implement the chosen scheme where already authorized projects can automatically fetch local secrets without re-entering the KeePassXC password for every terminal.
- Source: Local authoring based on KeePassXC `ai-secrets.kdbx` and the existing `keepassxc-local-secrets` skill.
- Destination: Helper scripts under `C:\Users\Administrator\.secrets`; global skill `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets`.
- Scope: Global skill update plus local helper scripts.
- Vetting: Local code only. No secret literals or stored master password. Broker caches secrets in memory and writes only endpoint/token session metadata.
- Pre-check: Python 3.14.0 is available; KeePassXC database and prior helper scripts exist.
- Action: Created `secret-broker.py`, `start-secret-broker.ps1`, `secret-broker-status.ps1`, `stop-secret-broker.ps1`, `get-local-secret.ps1`, `run-authorized-project.ps1`, `add-authorized-project.ps1`, and `authorized-projects.json`; updated the global skill to document broker usage.
- Post-scan: `skill-inventory-20260605-150601` generated. Total `SKILL.md`: 1887. Global: 86. Project/local: 1801. Unique names: 1758.
- Notes: Default broker endpoint is `127.0.0.1:47731`; default TTL is 8 hours; default authorized project is `E:\Project\杂项` for `DEEPSEEK_API_KEY` and `OPENROUTER_API_KEY`. Python compile and PowerShell parser checks passed; static scan found no common API key literals in helper scripts.

## 2026-06-05 15:19:59 - update KeePassXC skill to open visible password window

- Request: Make `keepassxc-local-secrets` guide agents to directly open a visible frontend/window during configuration so the user only needs to type the KeePassXC password locally.
- Source: Local update to existing KeePassXC broker workflow.
- Destination: `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets`; helper script under `C:\Users\Administrator\.secrets`.
- Scope: Global skill update plus local helper script.
- Vetting: Local script only. No secret literals or stored master password.
- Pre-check: `keepassxc-local-secrets` existed globally; broker scripts already existed.
- Action: Added `C:\Users\Administrator\.secrets\start-secret-broker-window.ps1`; updated skill description and broker instructions to prefer `Start-Process ... -WindowStyle Normal` when master-password input is needed.
- Post-scan: `skill-inventory-20260605-152130` generated. Total `SKILL.md`: 1887. Global: 86. Project/local: 1801. Unique names: 1758.
- Notes: The visible window runs `start-secret-broker.ps1` with `-NoProfile`, `-ExecutionPolicy Bypass`, and `-NoExit`. Parser check passed for `start-secret-broker-window.ps1`; static scan found no common API key literals in the updated files.

## 2026-06-05 15:28:36 - strengthen KeePassXC skill trigger description

- Request: Update `keepassxc-local-secrets` trigger conditions to mimic the concise 1Password skill description because agents could read the 1Password skill but not this skill in real tests. Overlap with 1Password is acceptable because 1Password will be removed later.
- Source: Local update based on the installed 1Password skill description pattern.
- Destination: `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets\SKILL.md`.
- Scope: Global skill update.
- Vetting: Local metadata-only edit. No external code and no secret literals.
- Pre-check: Existing description was broader and longer but less similar to the known-triggering 1Password CLI wording.
- Action: Rewrote frontmatter `description` around "Set up and use KeePassXC CLI", "reading/injecting/running secrets", project authorization, local broker, and visible password window behavior.
- Post-scan: `skill-inventory-20260605-152913` generated. Total `SKILL.md`: 1887. Global: 86. Project/local: 1801. Unique names: 1758.
- Notes: No behavior scripts changed. Static scan found no common API key literals in the updated skill file.

## 2026-06-05 15:34:00 - add Tavily key to KeePassXC local secrets

- Request: Store the updated Tavily key.
- Source: `E:\Project\api_key.xlsx` row pair for `tavily`, imported through the existing KeePassXC import workflow.
- Destination: KeePassXC entry `ai/tavily`; broker config `C:\Users\Administrator\.secrets\authorized-projects.json`; global skill `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets\SKILL.md`.
- Scope: Local secret store update plus global skill documentation update.
- Vetting: No secret values printed. Import log confirms created/updated entries only by name.
- Pre-check: Workbook contained `deepseek`, `openrouter`, and `tavily`; `tavily` value was treated as secret-like and redacted.
- Action: Created KeePassXC entry `ai/tavily`; added broker secret `TAVILY_API_KEY`; authorized it for `E:\Project\杂项` and `E:\Project\personal-agents`; added `ai/tavily` and `TAVILY_API_KEY` to the skill documentation.
- Post-scan: `skill-inventory-20260605-163009` generated. Total `SKILL.md`: 1863. Global: 62. Project/local: 1801. Unique names: 1741.
- Notes: Also corrected a mojibake project path in `authorized-projects.json`. Static scan found no common API key literals in scripts or skill files.

## 2026-06-05 17:12:42 - add background startup for KeePassXC secret broker

- Request: Explain whether the skill/broker must keep a process terminal open and change it so the broker can start in the background.
- Source: Local update to existing KeePassXC broker workflow.
- Destination: `C:\Users\Administrator\.secrets\secret-broker.py`; `C:\Users\Administrator\.secrets\start-secret-broker-background.ps1`; `C:\Users\Administrator\.secrets\start-secret-broker-window.ps1`; global skill `C:\Users\Administrator\.codex\skills\keepassxc-local-secrets`.
- Scope: Local helper scripts plus global skill update.
- Vetting: Local code only. No secret literals or stored master password. Password is entered via local UI and passed to broker stdin, not command-line args.
- Pre-check: Broker previously required a live interactive terminal for `getpass`.
- Action: Added `--password-stdin` support to `secret-broker.py`; created background starter with a Windows Forms password dialog; changed window wrapper to use the background starter; updated global skill instructions to prefer background startup.
- Post-scan: `skill-inventory-20260605-171443` generated. Total `SKILL.md`: 1865. Global: 63. Project/local: 1802. Unique names: 1742.
- Notes: Existing status and stop scripts still manage the background broker through `broker-session.json`. Python compile and PowerShell parser checks passed; static scan found no common API key literals in helper scripts or skill files.

## 2026-06-05 15:24:50 - inventory audit

- Request: 检查全局安装了哪些 skill，说明作用，并区分 Codex 原生 skill 和其它 skill。
- Source: Local global skill roots.
- Destination: E:\Project\personal-skills\workspace\skill-registry\global-skills-summary-20260605-all.json
- Scope: Global inventory audit only.
- Vetting: Not applicable; no external install.
- Pre-check: Latest inventory read from skill-inventory-latest.md.
- Action: Ran scan_skills.ps1 and extracted SKILL.md metadata from .codex, .agents, and .claude global roots.
- Post-scan: total 1887 SKILL.md; global 86; project/local 1801; unique names 1758.
- Notes: Codex native = C:\Users\Administrator\.codex\skills\.system (5). Other global = codex-user 44, agents-global 35, claude-global 2.

## 2026-06-05 15:33:46 - planned global skill deletion

- Request: 删除飞书相关 skill、interview-designer、supabase-postgres-best-practices、1password、claude-design、FFmpeg Video Editor。
- Source: Global roots under C:\Users\Administrator\.agents\skills and C:\Users\Administrator\.claude\skills.
- Destination: Backup before deletion under E:\Project\personal-skills\workspace\skill-registry\deletion-backups\.
- Scope: Global skill deletion.
- Vetting: Not applicable; deleting local installed skills.
- Pre-check: Matched 12 skill directories: 7 Feishu skills, 1password-1.0.1, ffmpeg-video-editor-1.0.0, interview-designer-1.0.0, supabase-postgres-best-practices, claude-design.
- Action: Pending backup and deletion.
- Post-scan: Pending.
- Notes: Will not delete unrelated project-local copies.

## 2026-06-05 15:34:53 - completed global skill deletion

- Request: 删除飞书相关 skill、interview-designer、supabase-postgres-best-practices、1password、claude-design、FFmpeg Video Editor。
- Source: C:\Users\Administrator\.agents\skills and C:\Users\Administrator\.claude\skills.
- Destination: Deleted from global roots; backup moved to E:\Project\personal-skills\workspace\migration-backups\skill-deletion-20260605-153359.
- Scope: Global skill deletion.
- Vetting: Not applicable; local deletion only.
- Pre-check: Matched 12 global skill directories.
- Action: Backed up and deleted 7 Feishu skills, interview-designer-1.0.0, supabase-postgres-best-practices, 1password-1.0.1, claude-design, ffmpeg-video-editor-1.0.0.
- Post-scan: skill-inventory-20260605-153440 generated. Total active SKILL.md: 1875. Global: 74. Project/local: 1801. Unique names: 1748.
- Notes: Initial backup location was counted by scanner, so backup was moved under workspace\migration-backups to avoid active skill inventory pollution. Target skills no longer found in global roots.

## 2026-06-05 15:57:15 - planned skill evaluation project setup

- Request: Update skill-registry-control with evaluation states, create skill evaluation project, exclude evaluation area from active inventory, and add a dedicated evaluation scanner.
- Source: Confirmed requirements from grill-me alignment.
- Destination: C:\Users\Administrator\.codex\skills\skill-registry-control and E:\Project\personal-skills\workspace\skill-evaluation.
- Scope: Global skill update plus local registry/evaluation project scaffolding.
- Vetting: Local changes only; no external install.
- Pre-check: skill-evaluation does not exist; scan_skills.ps1 currently scans E:\Project and needs explicit exclusion.
- Action: Pending implementation.
- Post-scan: Pending.
- Notes: Evaluation statuses: unreviewed, revising, passed, retired, backup-only. Evaluation skills keep standard SKILL.md but are excluded from active inventory.

## 2026-06-05 16:00:50 - completed skill evaluation project setup

- Request: Update skill-registry-control with evaluation statuses and create a dedicated skill evaluation project.
- Source: Confirmed grill-me requirements.
- Destination: C:\Users\Administrator\.codex\skills\skill-registry-control and E:\Project\personal-skills\workspace\skill-evaluation.
- Scope: Global skill update plus local evaluation project scaffolding.
- Vetting: Local changes only; no external install.
- Pre-check: skill-evaluation did not exist; active scanner needed an explicit evaluation exclusion.
- Action: Updated SKILL.md and agents/openai.yaml; added scan_evaluation.ps1; updated scan_skills.ps1 exclusions; created skill-evaluation README, registry, candidates status folders, reports, and templates.
- Post-scan: skill-inventory-20260605-160015 generated. Total active SKILL.md: 1875. Global: 74. Project/local: 1801. evaluation-index-20260605-160015 generated. Evaluation candidates: 0.
- Notes: Evaluation statuses are unreviewed, revising, passed, retired, backup-only. Evaluation candidates keep standard SKILL.md structure but are excluded from active inventory and should be scanned only by scan_evaluation.ps1.

## 2026-06-05 16:05:13 - planned evaluation quarantine

- Request: Move search-layer and pptx-generator into skill evaluation unreviewed status, then assess overlapping/incomplete skills.
- Source: C:\Users\Administrator\.codex\skills\search-layer; C:\Users\Administrator\.codex\skills\pptx-generator.
- Destination: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\.
- Scope: Global skill evaluation quarantine plus inventory/evaluation audit.
- Vetting: Local move only; no external install.
- Pre-check: Pending path verification.
- Action: Pending move and evaluation cards.
- Post-scan: Pending.
- Notes: No tombstone should be left in original global locations.

## 2026-06-05 16:06:54 - completed evaluation quarantine

- Request: Move search-layer and pptx-generator into skill evaluation unreviewed status, then assess overlapping/incomplete skills.
- Source: C:\Users\Administrator\.codex\skills\search-layer; C:\Users\Administrator\.codex\skills\pptx-generator.
- Destination: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\search-layer and pptx-generator.
- Scope: Global skill evaluation quarantine plus inventory/evaluation audit.
- Vetting: Local move only; no external install.
- Pre-check: Both global source directories existed; no unreviewed destination conflicts.
- Action: Moved both skills out of global active scope and created skill-level evaluation-card.md files.
- Post-scan: skill-inventory-20260605-160638 generated. Active total: 1873. Global: 72. Project/local: 1801. evaluation-index-20260605-160638 generated. Evaluation candidates: 2.
- Notes: Original global directories no longer exist. No tombstones left.

## 2026-06-05 16:26:04 - planned cleanup and evaluation quarantine

- Request: Delete write-a-skill, .agents skill-creator, duplicate gpt-image-2-style-library copies, self-reflection, debug-pro; move Codex skill-creator, minimax-pdf, Code, and automation-workflows into evaluation.
- Source: Global roots under C:\Users\Administrator\.codex\skills, C:\Users\Administrator\.agents\skills, and C:\Users\Administrator\.claude\skills.
- Destination: Evaluation candidates under E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed plus migration backup for deletions.
- Scope: Global skill deletion and evaluation quarantine.
- Vetting: Local lifecycle changes only; no external install.
- Pre-check: All target source directories exist; no evaluation destination conflicts.
- Action: Pending delete/move and evaluation cards.
- Post-scan: Pending.
- Notes: Keep Codex native .system/skill-creator active. Evaluation principle: only valuable/needs-rework skills go to evaluation; clearly problematic ones are deleted.

## 2026-06-05 16:28:03 - completed cleanup and evaluation quarantine

- Request: Delete clearly problematic/redundant skills and move valuable-but-needs-rework skills into evaluation.
- Source: Global roots under C:\Users\Administrator\.codex\skills, C:\Users\Administrator\.agents\skills, and C:\Users\Administrator\.claude\skills.
- Destination: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed plus deletion backup E:\Project\personal-skills\workspace\migration-backups\skill-cleanup-20260605-162624.
- Scope: Global skill deletion and evaluation quarantine.
- Vetting: Local lifecycle changes only; no external install.
- Pre-check: All target source directories existed; no evaluation destination conflicts.
- Action: Deleted write-a-skill, .agents skill-creator, .agents/.claude gpt-image-2-style-library, self-reflection, debug-pro. Moved Codex skill-creator, minimax-pdf, .agents Code, and automation-workflows into evaluation with evaluation cards.
- Post-scan: skill-inventory-20260605-162733 generated. Active total: 1863. Global: 62. Project/local: 1801. evaluation-index-20260605-162733 generated. Evaluation candidates: 6.
- Notes: Codex native .system/skill-creator remains active. One active global gpt-image-2-style-library remains under .codex. .claude has no active skills left. Non-Codex active global skills remain under .agents only.

## 2026-06-05 16:31:47 - planned non-Codex global skill consolidation

- Request: User confirmed no other agents depend on non-Codex global skill roots; move remaining .agents active skills into C:\Users\Administrator\.codex\skills and remove non-Codex skill directories where possible.
- Source: C:\Users\Administrator\.agents\skills active global skills.
- Destination: C:\Users\Administrator\.codex\skills.
- Scope: Global skill migration/consolidation.
- Vetting: Local migration only; no external install.
- Pre-check: Pending conflict check and move.
- Action: Pending migration of remaining .agents active skills.
- Post-scan: Pending.
- Notes: .claude has no active skills after previous cleanup.

## 2026-06-05 16:33:29 - completed non-Codex global skill consolidation

- Request: User confirmed no other agents depend on non-Codex global skill roots; move remaining .agents active skills into C:\Users\Administrator\.codex\skills and remove non-Codex skill directories.
- Source: C:\Users\Administrator\.agents\skills active global skills.
- Destination: C:\Users\Administrator\.codex\skills.
- Scope: Global skill migration/consolidation.
- Vetting: Local migration only; no external install.
- Pre-check: 18 active .agents skills found; no destination conflicts in .codex.
- Action: Moved 18 active .agents skill directories into .codex\skills. Deleted C:\Users\Administrator\.agents and empty C:\Users\Administrator\.claude\skills.
- Post-scan: skill-inventory-20260605-163302 generated. Active total: 1863. Global: 62. Project/local: 1801. By container: .codex 62 only for global. evaluation-index-20260605-163303 generated. Evaluation candidates: 6.
- Notes: Non-Codex global active skills are now 0. C:\Users\Administrator\.claude still exists for non-skill cache/projects, but its skills directory was removed.
## 2026-06-05 00:00:00 - create project skill

- Request: Create `windows-cn-agent-ops` skill for preventing, diagnosing, and capturing Windows Chinese path, encoding, and command-line failures.
- Source: Local design at `E:\Project\personal-skills\windows-cn-agent-ops\workspace\research\windows-cn-agent-ops-design.md`.
- Destination: `E:\Project\personal-skills\windows-cn-agent-ops\skill`.
- Scope: Project workspace skill body, not global install.
- Vetting: Not external; no external source vetting required.
- Pre-check: `skill-inventory-latest.md` checked; no `windows-cn-agent-ops` match found.
- Action: Planned creation.
- Post-scan: Completed with `scan_skills.ps1`; generated `skill-inventory-20260605-165542.*`, total SKILL.md increased to 1864 and unique names to 1742.
- Notes: Created project-local skill body at `E:\Project\personal-skills\windows-cn-agent-ops\skill`; validation passed with `quick_validate.py`; probe scripts tested against a Chinese path under `workspace\validation`.
## 2026-06-05 00:00:00 - install global skill

- Request: Install `windows-cn-agent-ops` globally.
- Source: `E:\Project\personal-skills\windows-cn-agent-ops\skill`.
- Destination: `C:\Users\Administrator\.codex\skills\windows-cn-agent-ops`.
- Scope: Global skill install.
- Vetting: Local project skill created in this workspace; no external source vetting required.
- Pre-check: Latest inventory shows only project-local `windows-cn-agent-ops`; destination does not exist.
- Action: Planned copy from project skill body to global skill directory.
- Post-scan: Completed with `scan_skills.ps1`; generated `skill-inventory-20260605-170422.*`, global SKILL.md count increased to 63.
- Notes: Installed runnable skill body only: `SKILL.md`, `references`, `scripts`, and `agents`. Inventory now shows two `windows-cn-agent-ops` entries: one global install and one project-local source copy; this duplicate name is intentional for global availability.
