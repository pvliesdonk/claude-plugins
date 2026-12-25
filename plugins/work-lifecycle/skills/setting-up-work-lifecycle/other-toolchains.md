# Rebuilding the scripts in another toolchain

For a repository that has no Python and whose owner has not accepted `uv`, and
for a Python repository whose owner rules out `uv` and asks for the rebuild.
There, the rebuild is the same scripts made to run on the repository's own
Python, in its own way and without `uv`; "the Python files" below are only the
copies the kit made.

Rebuild all six scripts in the repository's own toolchain. Each section says
what one script reads, checks, prints and exits with, where the kit names it,
and the cases that prove a rebuilt version.

## Rules for every script

- Read the Python script and its test file in `assets/repo/` for the exact
  wording of messages, the inputs of each case and the expected outcome.
- Keep the behaviour, the messages and the exit codes. A failing `git` or `gh`
  command, or one that is not on `PATH`, is reported in one line, not as a
  stack trace.
- Keep a rebuilt script's dependencies out of the project's own manifest
  where the toolchain allows a separate one (a module of its own under
  `scripts/`). Where it does not, name each dependency when you present.
- Do not install the Python files: `scripts/*.py`, the kit's files under
  `tests/` and `.python-version`. Delete them after the copy, before the first
  commit.
- Name the rebuilt script in every installed place that names the Python one,
  by command line or by path, comments included; name its rebuilt test where
  a test is named. The places are listed per script; confirm with a search for
  `check_`, `scripts.labels`, `labels.py`, `test_`, `python` and `uv`. In the
  workflows, replace the steps that set up `uv` with ones that set up the
  repository's toolchain, each action pinned by commit as its neighbours are.
- Outside the skills, a line that names `uv` or Python as the way to run a kit
  script or lefthook changes too, comments included, such as the
  `uv run lefthook` clause in the comment of `lefthook.yml`. Example wording
  about a project's own tools stays, such as "`mypy` on one file" in
  `REVIEW.md`.
- Change no other line of a skill. Wording that merely sounds like Python
  (`docstring`, `# noqa`, `path/file.py:42`) stays: it is example text, and
  the skills stay the same in every repository. The one exception is the form
  of a pin, under `check_references`.

**Proven** means that each case listed below has a test in the rebuilt suite,
with every input of the original, and that the suite passes. Write one test
per case under a name that can be matched to the listed one; do not condense
several into one. Report per script how many of its cases have a passing test,
for example `check_pr_title: 9 of 9`. A case about something the toolchain
does not have is reported by name with the reason, and counts as not proven.

## check_self_review

- **Called by**: `.lefthook/pre-push/self-review.sh` (`--hook`) and
  `.agents/skills/self-reviewing/SKILL.md` (`--record`); a comment in
  `lefthook.yml` names it.
- **Reads**: exactly one of the options `--record` and `--hook`, and stdin.
  With `--record`, stdin is the findings report. With `--hook`, stdin is what
  git gives a pre-push hook: one line per ref, `<local ref> <local sha>
  <remote ref> <remote sha>`.
- **Checks**, with `--record`: the report has a line `## Self-review
  <base>..<head>`, both names of 7 to 64 lower-case hexadecimal digits, and
  `HEAD` starts with the `<head>` of the first such line. It then writes the
  report to `self-review/<full sha>.md` in the git common directory, which
  every worktree of the clone shares.
- **Checks**, with `--hook`: the pushed commit of every branch has such a
  file. A deleted ref (a local sha of zeros) and a remote ref outside
  `refs/heads/` need none. The local ref may contain a space, so split each
  line from the right. Object names have 40 or 64 digits.
- **Prints**: on recording, one line on standard output with the first 12
  digits of the commit. Refusals and errors go to standard error. On refusing
  a push, one line per unreviewed branch, then two lines without a prefix: how
  to get a record, and the hint `LEFTHOOK_EXCLUDE=self-review git push`. Its
  other lines start with `self-review: `, except the usage and error of wrong
  options.
- **Exits**: 0 when recorded or when every branch has a record; 1 when the
  report or the push is refused, a line is malformed, or git fails; 2 when
  the options are wrong or stdin is a terminal.

Cases in `tests/scripts/test_check_self_review.py` (20):

The heading of a report:

- `test_report_whose_heading_names_head_is_accepted`
- `test_report_saved_with_windows_line_endings_is_accepted`
- `test_report_without_the_heading_is_refused`
- `test_report_of_another_commit_is_refused`
- `test_heading_with_too_short_a_commit_name_is_refused`

What a push sends:

- `test_every_branch_of_a_push_is_checked`
- `test_a_push_of_nothing_sends_no_commit`
- `test_deleting_a_branch_needs_no_review`
- `test_pushing_a_ref_that_is_not_a_branch_needs_no_review` (2 inputs)
- `test_sha256_object_names_are_read`
- `test_local_ref_with_a_space_is_read`
- `test_malformed_line_is_an_error` (2 inputs)

The whole script, against a real repository:

- `test_input_from_a_terminal_is_refused`
- `test_push_of_an_unreviewed_commit_is_refused`
- `test_push_passes_once_the_review_is_recorded`
- `test_a_review_of_another_commit_is_not_recorded`
- `test_one_unreviewed_branch_refuses_the_whole_push`
- `test_malformed_hook_input_refuses_the_push`
- `test_a_failing_git_command_is_reported_in_one_line` (2 inputs)
- `test_git_missing_from_path_is_reported_in_one_line`

## check_references

- **Called by**: the `references` command in `lefthook.yml`, the `references`
  job in `.github/workflows/ci.yml`,
  `.agents/skills/researching-references/SKILL.md` and
  `docs/design/reference/index.md`.
- **Reads**: the options `--root` (default `docs/design/reference`),
  `--repo-root` (where the paths of pins start, default the working directory),
  `--strict` and `--quiet`; `index.md` and `log.md` in the root, and as pages
  the other entries directly in it whose names end in `.md` in any letter case;
  and the test files that pins name. It needs a YAML parser and a CommonMark
  parser.
- **Checks the bundle**: the directory exists; `index.md` has
  `okf_version: "0.3"`, a text and not a number, in its frontmatter; every
  `## ` line of `log.md`, if that file exists, is a date `YYYY-MM-DD`.
- **Checks each page as a file**: a regular file, readable, UTF-8, with `.md`
  in lower case.
- **Checks each page's frontmatter**: a YAML mapping without a repeated key;
  every required key has a value; `type` is `Reference`; the text keys are text
  and not blank; `generated` and each entry of `verified`, when present, have
  an actor in `by` and a timestamp in `at`; `stale_after` is a timestamp;
  `status`, when present, is one of three values, and `deprecated` and
  `superseded_by` need each other; `sources` is a non-empty list whose entries
  have a unique `id`, a `resource` and an `accessed` date. A timestamp is a
  calendar date or an RFC 3339 date-time with an offset, and is checked as
  written, before any YAML timestamp type changes it.
- **Checks each page's body**: `[source: id]` names a declared source,
  `[observed: how]` says how, and `[pins: ...]` names a test that exists.
  Markers count only in the plain text a CommonMark parser yields, never in
  code, HTML or link definitions. The comment at the top of the Python script
  gives these rules in more detail.
- **Prints**: on stdout, unless `--quiet`, one line per page whose frontmatter
  can be read: its status, trust tier, the `at` of `generated` and
  `stale_after`, with `RE-RESEARCH` once `stale_after` has come, unless the
  page is deprecated; per finding on stderr, the path and what is wrong.
- **Exits**: 0 without findings, 1 with any, 2 when the options are wrong. A
  stale page is a finding only with `--strict`.

The form of a pin is the rebuilt checker's to define for the repository's
test framework: a test file and the name of a test in it. Change with it:

- the lines that show the form, in
  `.agents/skills/researching-references/SKILL.md` and its
  `reference-template.md`;
- the pin in `docs/design/reference/github-rulesets.md`, which names one of
  the kit's tests and now names its rebuilt version;
- the `glob` of the `references` command in `lefthook.yml`, which covers the
  files a pin can name.

In the cases on pins and on finding a test in a file, use the new form and
source files of the repository's language.

Cases in `tests/scripts/test_check_references.py` (53):

- `test_a_complete_page_has_no_finding`
- `test_a_missing_key_is_one_finding` (8 inputs)
- `test_a_key_with_no_value_is_one_finding` (8 inputs)
- `test_type_must_be_reference`
- `test_a_text_key_must_be_text_that_is_not_blank` (12 inputs)
- `test_stale_after_takes_a_date_or_a_date_time_with_an_offset` (4 inputs)
- `test_stale_after_refuses_anything_else` (12 inputs)
- `test_generated_by_takes_either_actor_form` (3 inputs)
- `test_generated_by_refuses_what_is_no_actor` (3 inputs)
- `test_generated_at_must_be_a_timestamp`
- `test_generated_must_be_a_mapping`
- `test_verified_takes_one_entry_or_a_list` (2 inputs)
- `test_verified_must_be_entries`
- `test_each_verified_entry_is_checked`
- `test_the_actor_and_timestamp_of_a_verified_entry_are_checked`
- `test_status_outside_the_three_is_a_finding` (3 inputs)
- `test_a_deprecated_page_names_its_successor`
- `test_a_successor_needs_status_deprecated`
- `test_the_successor_is_another_page_of_the_bundle` (6 inputs)
- `test_sources_is_a_non_empty_list` (3 inputs)
- `test_each_source_has_an_id_a_resource_and_an_accessed_date` (5 inputs)
- `test_frontmatter_is_read_through_a_byte_order_mark_and_windows_line_endings`
- `test_frontmatter_may_close_at_the_end_of_the_file`
- `test_frontmatter_that_cannot_be_read_says_why_on_one_line` (10 inputs)
- `test_a_repeated_key_is_named`
- `test_keys_of_different_types_are_no_repeat` (2 inputs)
- `test_keys_that_yaml_reads_as_equal_are_a_repeat`
- `test_a_merged_key_may_be_overridden_and_reused`
- `test_a_bare_equals_sign_is_a_key`
- `test_frontmatter_nested_too_deep_is_one_finding`
- `test_the_summary_is_one_line_whatever_the_values`
- `test_timestamps_are_read_as_written`
- `test_the_trust_tier_counts_only_current_reviews` (5 inputs)
- `test_without_generated_at_no_review_counts`
- `test_a_page_is_stale_from_the_utc_day_of_stale_after` (4 inputs)
- `test_a_deprecated_page_is_never_stale`
- `test_the_summary_line_marks_a_stale_page`
- `test_an_empty_bundle_passes`
- `test_the_repository_bundle_passes`
- `test_a_missing_bundle_is_a_finding`
- `test_index_declares_the_okf_version` (4 inputs)
- `test_log_headings_are_dates`
- `test_a_log_that_is_not_utf8_is_a_finding`
- `test_a_file_that_cannot_be_read_is_a_finding`
- `test_a_bundle_without_a_log_passes`
- `test_pages_are_the_md_entries_directly_in_the_root`
- `test_a_page_suffix_in_another_case_is_a_finding`
- `test_an_md_entry_that_is_no_file_is_a_finding`
- `test_a_bundle_file_that_is_no_file_is_a_finding`
- `test_a_bundle_that_cannot_be_listed_is_a_finding`
- `test_a_file_name_that_is_not_utf8_is_printed_escaped`
- `test_main_reports_each_finding_and_fails`
- `test_a_stale_page_fails_only_with_strict` (2 inputs)

Cases in `tests/scripts/test_check_reference_markers.py` (15):

- `test_a_well_formed_marker_has_no_finding` (8 inputs)
- `test_a_malformed_marker_is_a_finding` (6 inputs)
- `test_a_marker_naming_no_declared_source_is_found_when_sources_is_unusable`
- `test_markers_in_code_and_comments_are_not_read` (9 inputs)
- `test_a_marker_split_by_markup_is_not_read` (3 inputs)
- `test_a_marker_beside_code_is_read` (13 inputs)
- `test_a_pin_that_names_no_pytest_function_is_a_finding` (5 inputs)
- `test_defines_finds_a_function_at_the_top_level_only` (6 inputs)
- `test_a_pin_to_a_defined_test_has_no_finding`
- `test_each_pin_in_a_list_is_checked`
- `test_a_pin_to_an_undefined_test_is_a_finding`
- `test_a_pinned_file_with_a_byte_order_mark_is_read`
- `test_a_pinned_file_that_cannot_be_read_is_a_finding`
- `test_a_pin_outside_tests_is_a_finding`
- `test_main_reads_the_page_body_and_pins_from_the_repo_root`

## check_pr_title

- **Called by**: the `pr-title` job in `.github/workflows/ci.yml`; named in
  `AGENTS.md`, Conventions.
- **Reads**: one argument, the title.
- **Checks**: the whole title is `type(scope)!: subject`, where the scope and
  the `!` are optional, one space follows the colon and the type is one of
  the eleven that `AGENTS.md` lists; or it is `Revert "<title>"`, as git
  writes it. A trailing newline fails.
- **Prints**: on passing, one line with the title. On failing, the reason,
  the expected shape and the types on stderr, and on stdout one annotation
  line that starts with `::error title=Pull-request title::`.
- **Exits**: 0 when the title conforms, 1 when it does not, 2 unless there is
  exactly one argument.

Cases in `tests/scripts/test_check_pr_title.py` (9):

- `test_conventional_subject_passes` (3 inputs)
- `test_the_types_markdown_vault_mcp_adds_pass` (3 inputs)
- `test_git_revert_title_passes` (2 inputs)
- `test_title_of_another_shape_is_refused` (9 inputs)
- `test_type_outside_the_list_is_refused` (2 inputs)
- `test_types_are_the_ones_agents_md_lists`
- `test_main_passes_a_conforming_title`
- `test_main_fails_with_an_annotation`
- `test_main_wants_exactly_one_title` (2 inputs)

## check_protection

- **Called by**: `.github/workflows/protection.yml`, which also lists it as a
  path that starts the workflow and names its test in a comment. Named in
  `.agents/skills/repository-protection/SKILL.md`,
  `docs/contribute/repository-protection.md`,
  `docs/design/reference/index.md` and
  `docs/design/reference/github-rulesets.md`, which also names its test.
- **Reads**: `.github/repository-settings.json` and every
  `.github/rulesets/*.json` from the working directory; on stdin one JSON
  object with the live state, `settings` and `rulesets`.
- **Checks**: every key the files set has the same value and JSON type live;
  a key the files leave out is not compared. Lists match in any order when
  they have equal length and every item can be paired with a different live
  item, which takes a maximum matching and not a first fit. Rulesets are
  matched by name. A ruleset that is not applied, and a live one that no file
  names, are differences.
- **Prints**: one line per difference on stderr, with its place and, for a
  value that differs, the expected value and the value found; on a match, one
  line on stdout with the number of ruleset files; when something cannot be
  used, one line on stderr with the reason.
- **Exits**: 0 on a match, 1 on a difference, 2 when a file or the live state
  cannot be used.

Cases in `tests/scripts/test_check_protection.py` (18):

- `test_live_state_with_extra_fields_and_another_order_matches`
- `test_a_setting_changed_by_hand_is_reported`
- `test_a_missing_key_is_reported`
- `test_an_unapplied_ruleset_is_reported`
- `test_a_live_ruleset_no_file_names_is_reported`
- `test_a_required_check_added_by_hand_is_reported`
- `test_a_rule_replaced_by_hand_is_reported`
- `test_a_value_of_another_shape_or_value_is_reported` (5 inputs)
- `test_rulesets_that_cannot_be_matched_by_name_are_refused` (3 inputs)
- `test_main_reads_the_files_and_passes_when_they_match`
- `test_main_fails_and_names_each_difference`
- `test_main_reports_a_file_it_cannot_use` (3 inputs)
- `test_main_reports_a_live_state_it_cannot_use` (3 inputs)
- `test_every_required_check_is_the_name_of_a_job_in_ci`
- `test_every_required_check_must_come_from_github_actions`
- `test_a_list_matches_when_only_one_pairing_of_items_fits`
- `test_one_live_item_is_not_matched_twice`
- `test_every_step_of_the_protection_workflow_fails_on_a_failed_pipe`

## labels

- **Called by**: the owner, by hand; a comment in `.github/labels.toml` names
  it and its test.
- **Reads**: an optional path to a TOML file, default `.github/labels.toml`,
  with one `[[label]]` table per label.
- **Checks**: there is at least one label; each has a `name`, `color` and
  `description` that is text and not blank; the colour is six lower-case
  hexadecimal digits; the description has at most 100 characters; no two names
  are equal when letter case is ignored.
- **Prints**: per label, in the file's order, one line
  `gh label create <name> --color <color> --description <description>
  --force`, each field quoted for a POSIX shell. It prints only, and changes
  nothing on GitHub.
- **Exits**: 0 when the commands are printed; 2, with the path and the reason
  on stderr and nothing on stdout, when the file cannot be read or is
  malformed, and also when the arguments are wrong.

Cases in `tests/scripts/test_labels.py` (8):

- `test_parse_reads_labels_in_file_order`
- `test_parse_refuses_a_malformed_file` (9 inputs)
- `test_commands_quote_each_field_for_the_shell`
- `test_main_prints_one_command_per_label`
- `test_main_reports_a_file_it_cannot_read` (3 inputs)
- `test_the_repository_labels_file_is_valid`
- `test_every_issue_form_applies_only_listed_labels`
- `test_main_reports_an_os_error_that_has_no_strerror`

## check_merge_method

- **Called by**: the `merge-method` job in `.github/workflows/ci.yml`; named
  in `docs/contribute/integration-branches.md`,
  `docs/contribute/repository-protection.md` and
  `.agents/skills/repository-protection/SKILL.md`.
- **Reads**: two arguments, the commits `main` pointed to before and after a
  push; the environment variable `REPO`, as `owner/name`; the commits through
  `git`; the pull requests of a commit through
  `gh api repos/<REPO>/commits/<sha>/pulls`.
- **Checks**: each merge commit on the first-parent line of the push belongs to
  a pull request (the first one `gh` lists) whose source branch starts with
  `integration/` and lies in the same repository, not in a fork. A `before` of
  zeros means that the push created the branch; then only the `after` commit is
  looked at.
- **Prints**: one line per wrong merge commit on stderr, with its first seven
  digits, the branch it came from or that it belongs to no pull request, and
  the rule, after `merge-method: `. A branch in a fork is printed as
  `fork:<branch>`.
- **Exits**: 0 without a wrong merge commit; 1 with one, or when `git` or
  `gh` fails; 2 when an argument or `REPO` is missing.

Cases in `tests/scripts/test_check_merge_method.py` (8):

- `test_merge_commit_from_an_integration_branch_passes`
- `test_merge_commit_from_another_branch_fails`
- `test_merge_commit_without_pull_request_fails`
- `test_squash_commits_are_not_listed`
- `test_merges_inside_an_integration_branch_are_not_listed`
- `test_zero_before_checks_the_head_commit_only`
- `test_a_branch_of_a_fork_is_not_an_integration_branch` (3 inputs)
- `test_a_commit_without_pull_request_has_no_source_branch`

## The instruction files

No script belongs to these cases. They hold `AGENTS.md`, `CLAUDE.md` and the
`.claude/skills/` symlinks to their shape; rebuild them beside the others.

Cases in `tests/test_agent_instructions.py` (4):

- `test_agents_md_within_always_loaded_budget`
- `test_claude_md_is_the_stub`
- `test_skill_link_resolves_into_agents_skills` (9 inputs)
- `test_other_claude_skills_only_constrained_when_symlinked`
