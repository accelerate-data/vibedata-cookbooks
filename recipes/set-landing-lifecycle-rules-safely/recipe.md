---
id: set-landing-lifecycle-rules-safely
title: Set storage lifecycle rules on landing data with proof that no live table loses a file
trigger:
  - Landing storage keeps growing because every delivered file stays in the most expensive tier forever.
  - Someone wants to archive or delete old landing files, but nobody knows which tables still read them.
  - A lifecycle rule based on file age is already active, and a table that reads the same storage has started to fail.
description: Show each landing path with its size, the tables and loads that read it and a proposed rule to move or delete old files. After approval, set the rules on the storage account or bucket, then check that the active rules match, the stored data changed as expected and every live table still has all its files.
pitch: Cut the cost of old landing files without archiving or deleting a file that a live table still needs.
search_title: Set safe lifecycle rules on landing storage
search_description: "Review a planned Vibedata doctor Recipe: see which tables read each landing path, then approve rules that archive or delete only files nothing needs."
job_category: maintain
area: cloud-resources
readiness: planned
surfaces:
  - doctor
output: action
function:
  - cross-functional
domain_objects:
  - storage_account
  - landing_path
  - lifecycle_rule
  - table
works_with:
  clouds:
    - azure
    - aws
qualifiers:
  - Needs a sign-in that can list the files and change lifecycle rules on the storage account or bucket.
  - Needs read access to the platforms that read the storage; a path with unchecked readers gets no rule.
  - Covers Azure Blob Storage, Data Lake Storage Gen2 and Amazon S3. Fabric OneLake counts only as a reader.
  - Archiving or cleaning up a live table's own old files is a different job and is not covered.
  - Both clouds apply rules with a delay, on S3 sometimes days or weeks, so the final check needs a later visit.
  - Planned until a release has the Doctor's Snowflake and MotherDuck commands and keeps Doctor Recipes out of Intents.
  - The handoff from the Doctor to an Intent still needs testing on a real installation.
  - Complete outcome assessed on neither listed cloud yet.
related:
  - file-drop-to-bronze
  - catch-up-missing-or-late-file-drop
  - upgrade-engine-keep-files-readable
  - keep-workloads-inside-capacity-budget
---

## Prompt

Set lifecycle rules on the landing data in <storage_account_or_bucket> so that old files move to a cheaper tier or are deleted, and no live table loses a file. Change nothing until I approve. First show me every path under <landing_paths>: its files, bytes and ages, each table, load or other reader that uses it and how you know, any rule already active on it, and the rule you propose or the reason it gets none. For each proposed rule, list the files it would act on today, and prove that none of them, and no file that arrives later under the same path, belongs to a live table. Give me this as a file, with the cost effect and what cannot be undone. After I approve, set exactly those rules, keep every other rule in place and read the result back. When the rules have run, show the stored bytes by tier before and after against what you predicted, and check that every live table still has all its files. Until then, report the outcome as open.

## Verified by

- Every path in scope is listed with its files, bytes, age range, readers, active rules and one result: a proposed rule, or no rule with the reason. Each file counts once, and the totals equal a separate full listing of the landing paths in scope.
- Readers include tables in the path, external tables, shortcuts, stages, clones, loads that list or reread files, load state such as stream checkpoints, and table logs found in the listing. Each names the platform or file that shows it. A platform that could not be read is named.
- A path gets a new rule, or a change that reaches more files or acts sooner, only when every platform that the Doctor can reach was read for it, and the owner of any other reader said what it reads. Where no reader was found, the path's owner confirmed that nothing needs the files.
- No file that a new or changed rule acts on is in the current version of a live table, in the history that the table still keeps, in its log or in a clone. This comes from comparing two file lists, one from the storage and one from the tables.
- No new or changed rule's path contains a live table's folder or a load's saved state, or matches its name in part, so files written later are safe too. A rule for landing/a that would also reach landing/ab counts as a match.
- Files rejected or not loaded (including no load record) are listed; no new or changed rule deletes or archives a rejected or overdue one unless its owner approved losing it. Each rule waits at least the approved load delay from arrival. Files kept for replay, law or audit stay readable as approved.
- The operator saw each path, its readers, the proposed rule, the files it would act on, that it will also act on later files that were never loaded, what cannot be undone, and the cost effect with its price source or the reason it has no figure, and approved them before anything changed.
- The rules read back from the storage equal the approved ones, and every rule that was there before and not named in the approval is unchanged. The earlier configuration is saved.
- After the rules have run, files and bytes by tier match the prediction within the approved difference, allowing for files that arrived since. A move to a colder tier shows as a shift between tiers, not as a fall in total bytes.
- Deleted data that soft delete, versions or snapshots still hold is counted as stored, with the date it goes. It is never reported as saved.
- After the rules have run, every file that each live table needs is present and in a tier that can be read at once. Any missing or archived file is named with its table.
- An outcome is reported as open, with the next check's date, while the rules' effect is not yet visible in a new listing, a table is unread, an active rule covers a live table or a rejected or overdue file, or conflicts with an approved one, or a difference in bytes is unexplained.

## Agent guidance

### Instructions

Read the vendor's current lifecycle pages and prices, and record the account's redundancy, versioning, soft delete, holds and tracking. List the storage to its last page and save it. Find readers in every workspace and account the sign-in can see: table locations, external tables, stages and volumes, shortcuts, clones, load definitions and access logs. Look in the listing and beside the landing paths for table logs and checkpoints. Read each table's own file list, with its kept history and files outside its folder. Compare the listing with load records to find files not yet loaded. Flag at once an active rule that already covers a live table. No rule can exclude a path, and a path matches by its first characters, so use full approved paths that end with a slash. Age counts from the last write, or on Azure from creation or last access if the rule says so, never from the business date, and a file renamed into place on Azure Data Lake keeps its old date; old versions count differently on each cloud. Work out by script what each rule would act on. Show minimum storage periods, charges to move and read back, and small files that will not move. A write replaces the whole configuration, so just before, read it and the paths' readers again, stop if either changed, and send the old rules and settings with the new ones. With versions on, state which rule removes the old ones. If a load must change before a path is safe, create an Intent with the path, the load and the finding.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which storage accounts, buckets and landing paths are in scope, does any code or tool also set their lifecycle rules, and which platforms and teams outside Vibedata may read them?
- For each kind of landing data, after how many days should files move to a colder tier or be deleted, and what must be kept for legal or audit reasons?
- How late may a load run, or a rejected file be settled, and still need its landing files? Can files arrive with an old date? How far back must a load be able to run again, and how long may it wait for an archived file?
- Who owns each path, who confirms that nothing needs the files when no reader is found, who may approve losing a file that was never loaded, and which registered tables, if any, are no longer live?
- How should old versions, snapshots and soft-deleted files be handled, and when may they be removed for good?
- Should an active rule that already covers a live table, or conflicts with the new ones, be changed now, or stay until its owner agrees, with the outcome reported as open?
- Do you approve these exact rules, their cost and the permanent deletions, for each path?
- Who comes back to check the result after the rules have run, when, and what difference in bytes is acceptable? Where may the file lists be kept, and for how long?

### Guardrails

- Never set, change or remove a rule before the operator approves the exact rules. Approval of a move to a colder tier does not approve a deletion.
- Never put a rule on a path that holds a live table's files, its log or a load's saved state, even when the files are old. An old file can be part of the current version.
- Never propose deleting or archiving under a path before the operator has said what must be kept for legal or audit reasons. Propose no such rule, not even with a longer wait, while the path holds a rejected file, or an unloaded one past the approved load delay, unless its owner approved losing it.
- Never call a path unused because no reader was found or a platform could not be read. Treat every registered table as live until its owner says otherwise.
- Never drop or rewrite an existing rule without approval, even when the write replaces the whole configuration.
- Never delete or move files directly to speed up the result, and never turn off or shorten versioning, soft delete, a hold or a lock.
- Never say that removing a rule brings files back. It only stops later actions, after a delay.
- If the active rules differ from the approved ones, stop and report the actual state before any retry.
- If a live table has lost a file, report it at once, propose stopping the rule, and list what can still be restored and until when.
- Never report savings from a prediction, or from a tier change alone without the charges for moving and reading back.
