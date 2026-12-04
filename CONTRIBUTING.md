# Contributing

Create a topic branch from `main`, such as `feat/role-mentions` or `fix/record-links`, and open a pull request targeting `main`. Rebase onto `main` when GitHub requires an up-to-date branch.

Write commit messages and PR titles in English using [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

```text
feat(tasks): add role mentions
fix(cli): handle missing reviewers
docs: explain workspace configuration
feat(config)!: rename the task view setting
```

The subject uses `type(scope)!: description`, with an optional scope and breaking-change marker. Supported types are `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, and `revert`. CI checks the PR title and all new commits for the format and ASCII text. Put localized examples in files or in the PR description.

`main` requires a pull request and a passing **Commit and skill checks** job. The repository uses squash merges with the PR title as the default commit subject.

## Releasing to SkillHub CN

1. Use a [SkillHub CN](https://skillhub.cn/tutorials) publishing account with a personal `skh_` API token. Save it as `SKILLHUB_TOKEN` in the GitHub Actions `skillhub` environment.
2. For a preview, run **SkillHub CD** manually on `main`. It validates the package with the official CLI and attaches the ZIP to the run.
3. Publish a regular GitHub Release from a `vX.Y.Z` tag on `main`, with release notes for the SkillHub changelog. The workflow packages the tagged revision, derives the SkillHub version from the tag, and submits it for review as `feelinghub-ai-feishu-company-tasks`. Review and listing status are managed in SkillHub.

The package includes the public skill files, sample configuration, and license. The packager injects SkillHub metadata into the ZIP while preserving the repository's Codex skill metadata.
