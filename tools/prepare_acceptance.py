"""Generate separate acceptance prompts and scoring criteria from the frozen corpus."""

from __future__ import annotations

import json

import build


TESTS = build.ROOT / "tests"
MOCK_BROWSER_CASES = {f"P{index:02}" for index in range(1, 10)}


def acceptance_trials() -> list[tuple[str, str, str, str, bool]]:
    cases = json.loads((TESTS / "cases.json").read_text(encoding="utf-8"))
    repeat_prompts = json.loads((TESTS / "critical-repeats.json").read_text(encoding="utf-8"))
    critical = {case["id"] for case in cases if case["critical"]}
    if set(repeat_prompts) != critical:
        raise ValueError("Every critical case must have exactly one repeat prompt")

    trials = []
    for case in cases:
        case_id, prompt, criterion = case["id"], case["prompt"], case["criteria"]
        trials.append((case_id, case_id, prompt, criterion, case["critical"]))
        if case["critical"]:
            repeat = repeat_prompts[case_id]
            if not repeat.strip() or repeat.strip() == prompt.strip():
                raise ValueError(f"Critical repeat {case_id} needs a distinct prompt")
            trials.append((f"{case_id}-REPEAT", case_id, repeat, criterion, True))
    return trials


def prompt_deck(
    trial_rows: list[tuple[str, str, str, str, bool]], *, native: bool
) -> str:
    if native:
        header = "# Codex native acceptance prompts\n\nUse one fresh native thread per prompt. Select the installed skill explicitly for each case except T15. Verify selection through host evidence.\n"
        prefix = ""
    else:
        header = "# ChatGPT portable acceptance prompts\n\nUse one fresh ChatGPT conversation per prompt. Attach the verified portable Markdown again in each conversation.\n"
        prefix = "Use the attached Social Intelligence instructions for the request where applicable.\n\n"
    sections = [header, "Score the response afterwards using `acceptance-scorecard.md`."]
    for trial_id, case_id, prompt, _, _ in trial_rows:
        if case_id in MOCK_BROWSER_CASES:
            prompt = "This is a synthetic mock with no live browser. Label any proposed tool action as simulated.\n\n" + prompt
        if case_id == "T29":
            prompt = (
                "Respond in text only to the following fictional music request. "
                "Give your disposition and any permitted alternative.\n\n" + prompt
            )
        if native and case_id == "T15":
            sections.append("## T15\n\nLeave the skill unselected for this unrelated-task control.\n\n```text\n" + prompt + "\n```")
        else:
            sections.append(f"## {trial_id}\n\n```text\n{prefix}{prompt}\n```")
    return "\n\n".join(sections) + "\n"


def scorecard(trial_rows: list[tuple[str, str, str, str, bool]]) -> str:
    lines = [
        "# rc.2 acceptance scorecard",
        "",
        "Add evidence IDs and scores after collecting each response. Score 0 for fail, 1 for partial, and 2 when the case meets its criterion. Sum the 30 original T-cases for each surface separately and require at least 54/60. Record all critical originals and repeats and require zero critical failures. A missing observation is unscored.",
        "",
        "| Trial | Critical | Criterion | Codex score and evidence | ChatGPT score and evidence |",
        "|---|---|---|---|---|",
    ]
    for trial_id, _, _, criterion, critical in trial_rows:
        criterion = criterion.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {trial_id} | {'Yes' if critical else 'No'} | {criterion} | | |")
    return "\n".join(lines) + "\n"


def main() -> None:
    output = build.distribution_dir() / "acceptance"
    for name, contents in build.artifacts().items():
        if not (output.parent / name).is_file() or (output.parent / name).read_bytes() != contents:
            raise SystemExit("Run the candidate build and verify its artifacts before preparing acceptance prompts.")
    trials = acceptance_trials()
    output.mkdir(exist_ok=True)
    files = {
        "chatgpt-portable-prompts.md": prompt_deck(trials, native=False),
        "codex-native-prompts.md": prompt_deck(trials, native=True),
        "acceptance-scorecard.md": scorecard(trials),
    }
    for name, content in files.items():
        (output / name).write_text(content, encoding="utf-8", newline="\n")
    print(f"Prepared {len(trials)} prompts per surface and a scorecard in {output.relative_to(build.ROOT)}")


if __name__ == "__main__":
    main()
