# Git 2.98.0

The official manual of Git 2.98.0 (tagged 2026-12-21, commit `dec13ab`), converted to
Markdown from the HTML documentation that the Git project publishes for this release.
Licence: GPL-2.0 ([COPYING](COPYING)). The Pro Git book is not included.

**Check the installed version first.** `git --version` can be much older than 2.98.0, for
example the Git that comes with macOS. A page here can describe an option that an older
Git doesn't have.

## Layout

| Folder | Holds |
|---|---|
| `content/commands/` | One page per command: `git-switch.md`, `git-stash.md`, …, plus `git.md`, `gitk.md`, `gitweb.md`, `scalar.md`. `git-config.md` lists every setting |
| `content/files-and-syntax/` | `gitignore.md`, `gitattributes.md`, `githooks.md`, `gitmodules.md`, `gitmailmap.md`, `gitrevisions.md` (how to name commits and ranges), `gitrepository-layout.md`, `gitweb.conf.md` |
| `content/guides/` | `gittutorial.md`, `giteveryday.md`, `gitfaq.md`, `gitglossary.md`, `gitworkflows.md`, `gitmergeconflicts.md`, `user-manual.md`, `gitcredentials.md`, `gitsubmodules.md`, `gitcli.md`, `gitdatamodel.md`, `gitsecurityboundary.md`, `BreakingChanges.md`, … |
| `content/guides/howto/` | Articles on single tasks, such as `revert-a-faulty-merge.md` |
| `content/release-notes/` | `2.98.0.md` |

## Where to look for…

| Task | File(s) |
|---|---|
| Switch branches, or create one; what happens to local changes | `commands/git-switch.md` |
| Throw away changes in a file, or unstage it | `commands/git-restore.md`; how reset, restore and revert differ: `commands/git.md` |
| Set changes aside and get them back | `commands/git-stash.md` |
| See what changed | `commands/git-status.md`, `commands/git-diff.md` |
| Commit, amend | `commands/git-commit.md` |
| List, rename, delete branches; upstream | `commands/git-branch.md` |
| Get a repository, or updates | `commands/git-clone.md`, `commands/git-fetch.md`, `commands/git-pull.md` |
| Move a repository as one file | `commands/git-bundle.md` |
| Solve merge conflicts | `guides/gitmergeconflicts.md`, `commands/git-merge.md` |
| Ignore files | `files-and-syntax/gitignore.md` |
| Name a commit or a range (`HEAD~3`, `@{u}`, `A..B`) | `files-and-syntax/gitrevisions.md` |
| A setting | `commands/git-config.md`; many command pages repeat their own settings under CONFIGURATION |
| A word you don't know | `guides/gitglossary.md` |
| What will change in Git 3.0 | `guides/BreakingChanges.md` |

## Version notes

- The version number jumps from 2.56 to 2.98: this release prepares for Git 3.0
  (`release-notes/2.98.0.md`).
- Planned for Git 3.0, not in this version yet: SHA-256 for new repositories, the
  "reftable" format for references, and `main` as the name of the first branch
  (`guides/BreakingChanges.md`).
- `git switch -m` and `git checkout -m` stash conflicting local changes and apply them
  again after the switch (`commands/git-switch.md`, option `--merge`).
- `git stash save` is deprecated in favour of `git stash push`.
- `git blame` uses a `.git-blame-ignore-revs` file by itself when there is one.
- `git history` is experimental; 2.98.0 adds `git history squash`.

## Search tips

- Git's own words: the "index" is the staging area, the "working tree" is your files,
  "tracked" means that Git knows the file, "detached HEAD" means that you are not on a
  branch.
- Option lists are bullet lists: grep for "- `--orphan" to find the text about an option.
- Large pages (`git-config.md`, `git-log.md`, `git-rebase.md`) answer many questions: read
  on from the hit.
