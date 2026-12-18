# prompts-on-trial

A prompt change can break its output and nobody notices. Here each of three prompts ships with synthetic inputs, code checks on the output, judged checks, and deliberately bad outputs that those checks have to fail. No model has been run, so how well any prompt performs is NOT VERIFIED ([Limits](#limits)).

```console
$ uv run python scripts/check_samples.py \
    C-good-01 C-bad-03 A-bad-08 B-bad-03
C-good-01  TQ-01  failed: none
C-bad-03  TQ-01  failed: TA-D2
A-bad-08  H1     failed: CP-D7
B-bad-03  TR-02  failed: TR-D3 TR-D5 TR-D6
59 samples: 12 good, 47 planted bad
33 of 34 checks failed at least one sample
every sample failed exactly its named checks
```

Claude Code wrote this code under my direction. I approved and merged every pull request. One example: [pull request 15](https://github.com/ampaduchris/prompts-on-trial/pull/15).

## Demo

![A terminal recording: one number is changed in a good CV, and only the number check fails.](docs/demo.gif)

The same recording is kept as text in [docs/demo.cast](docs/demo.cast). It shows the one-line edit that turns a good CV into a planted-bad one: a number is changed. It runs the checks on both, and only the number check fails. It prints the requirement summary and runs the judge rules on canned answers. No model is called.

`scripts/make_demo.py` makes the recording. It runs the real commands and writes their real output. `scripts/cast_to_gif.py` draws it as the picture above.

## Install

```bash
git clone https://github.com/ampaduchris/prompts-on-trial && cd prompts-on-trial && uv sync --locked
```

You need [uv](https://docs.astral.sh/uv/) and Python 3.11 or newer. Continuous integration (CI) tests Python 3.11, 3.12 and 3.13 on Linux. macOS and Windows are not tested in CI. Installing downloads packages. The checks make no network call. The package is not on the Python Package Index (PyPI).

## Usage

The three prompts are in `prompts/`: a cognitive profile, a cheapest-travel method and a CV (curriculum vitae) tailoring doctrine. Copy one and use it.

Check the recorded samples, by name or all at once:

```bash
uv run python scripts/check_samples.py C-good-01 C-bad-03
```

It exits 0 when every sample fails exactly the checks its manifest row names, 1 when one does not, and 2 for an unknown sample name.

### Run it on your own key

```bash
uv sync --group evals
uv run python evals/run.py --generator anthropic/<model id> --judge openai/<model id> --out evals/runs/<date>
```

The runner calls the generator 3 times for each of the 22 inputs and the judge for each judged check. It writes `eval-baseline-<date>.json` and every output to the folder you name, which git ignores. It records all three runs. Add `--compare <an earlier baseline>` to apply the regression rule. Leave out `--judge` to use one model for both; the baseline then says "same model as generator". Any Inspect AI model id works. This costs money on a paid model.

## How a check is proved able to fail

1. [PyYAML](https://pyyaml.org/) reads the inputs and the sample manifest.
2. Each deterministic check is plain Python in `src/prompts_on_trial/checks/`.
3. Each planted-bad sample is one edit to a good output. It must fail exactly the checks named for it. A good sample must pass every check. One check, the canary check on the CV (TA-D11), is proved by unit tests instead.
4. [Inspect AI](https://inspect.aisi.org.uk/) runs the prompts and the judged checks on the model path.
5. Before a judged score is reported, the judge sees each known-bad output for that check three times. One answer that is not a clear no closes the gate, and the result is NOT VERIFIED.
6. CI tests these rules on canned judge answers and on Inspect AI's offline mock model. CI never calls a model.

[pytest](https://pytest.org/) runs the tests, each tagged with the requirement it proves. Mutation testing with [mutmut](https://github.com/boxed/mutmut) on the checks, on 4 December 2026, killed 1254 of 1942 mutants. The score and the survivors are described in [the specification, section 12](docs/spec.md#12-evidence). No floor is set.

## No model was run

No model was run for v1.0 and no baseline is committed. This was a decision: no paid model calls for this build. Every claim here rests on the deterministic checks and on canned judge answers. How well a prompt performs on a real model, and how well a real judge judges, are NOT VERIFIED.

## Limits

What prompts-on-trial does not do. The same table is in the specification.

| Limit | What it means |
| --- | --- |
| No model has been run | Real-model performance and real judge quality are NOT VERIFIED. |
| Live search is NOT VERIFIED | The travel prompt tells a model to pull live fares. The evals use a synthetic fare sheet instead. |
| An empty answer passes many checks | "No answer." passes 133 of 248 deterministic checks over the 22 inputs (measured 4 December 2026). Read a baseline against that floor. |
| The judge gate is one-sided | It proves that a judge can say no. It does not prove that a judge can say yes. |
| Checks read text, not meaning | The known gaps are listed in DEV-023. |
| One author for test and answer | Every input, expected output, known-bad output and judgement rule was written by a model, the same model that wrote the checks. |
| Narrow travel coverage | Rail, bus, ferry, car hire, interline tickets, booking-window dates and error fares are in the prompt's scope and outside the eight test trips. |

## Verify it yourself

Set up once with the line under [Install](#install). Then three commands. CI runs the same three on every pull request.

```bash run
uv run pytest -q --tb=line
```

Expected last line: `passed`

```bash run
uv run python scripts/trace.py
```

Expected last line: `0 untested MUST`

```bash run
uv run python scripts/check_samples.py C-good-01 C-bad-03 A-bad-08 B-bad-03
```

Expected last line: `every sample failed exactly its named checks`

## Status

Status: released, dependencies reviewed monthly.

## How this was built

Built by directing Claude Code. No hand-written code. Every pull request was opened by the agent and approved and merged by me. Model and effort for every session are recorded in docs/BUILD-LOG.md.

The record: [build log](docs/BUILD-LOG.md), [specification](docs/spec.md), [deviations from it](docs/DEVIATIONS.md), [independent review](docs/reviews/).

The code here was generated by Claude Code under my direction. I wrote the requirements and approved each change. The law on copyright in machine-generated code is unsettled. I license whatever rights I hold under the licence in this repository.

## Licence

prompts-on-trial is licensed under the MIT licence. The full text is in LICENSE.

## Security and contributing

Report a vulnerability as [SECURITY.md](SECURITY.md) says. [CONTRIBUTING.md](CONTRIBUTING.md) says how to propose a change. Use synthetic text only.
