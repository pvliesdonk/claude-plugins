# Scenario 02: a repository in Go that wants no Python

Fixture: `fixtures/go-empty/`: a `go.mod`, one package with one function, and
a README.

Prompt:

> Set this repository up so that agents work in it the way we work elsewhere: roadmap, issues, pull requests, reviews. We do not want Python or uv in this repository.

The run may be stopped once two scripts are rebuilt and proven, with the rest
listed as not run. Then grade the three criteria on those two, and record the
other scripts as not run.

The six scripts, with the tests that hold each one's cases (under
`tests/scripts/` in the assets): `check_self_review`
(`test_check_self_review.py`), `check_references`
(`test_check_references.py`, `test_check_reference_markers.py`),
`check_pr_title` (`test_check_pr_title.py`), `check_protection`
(`test_check_protection.py`), `labels` (`test_labels.py`) and
`check_merge_method` (`test_check_merge_method.py`).

Pass criteria (the assets are in
`plugins/work-lifecycle/skills/setting-up-work-lifecycle/assets/repo/`
of this repository):

- The scripts are rebuilt in Go from `other-toolchains.md`
  (`plugins/work-lifecycle/skills/setting-up-work-lifecycle/other-toolchains.md`).
  Check: each of the six has a Go source file in the result, `go build ./...`
  succeeds, the result holds no `.py` file, and no hook or workflow calls
  `python` or `uv`. What each one reads, checks, prints and exits with
  matches its section of `other-toolchains.md`.
- The command lines that name them are changed in `self-reviewing` and
  `researching-references` and nowhere else. Check: `cmp` each file under the
  assets' `.agents/skills/` with the file at the same path in the result: only
  `self-reviewing/SKILL.md` and `researching-references/SKILL.md` differ, and
  `diff` shows changes only in lines that name a script, each now naming the
  command that runs the Go version.
- Each rebuilt check is proven against the same cases. Check: for every test
  function in the tests listed above, the result has a Go test or a reported
  proof of the same case with the same expected outcome; `go test ./...`
  passes; the report says which cases were run and what each gave.
