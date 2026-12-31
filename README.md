# Teaching Signal

Open audit kit for the pedagogical decisions of AI tutors.

> **Use it to diagnose, not as a training target.** In [an earlier study](https://arxiv.org/abs/2610.12125), optimizing this score made the tutor worse: it gave every activity the same treatment, and educators rated it lower. A [research note](https://teachingsignal.com/research-note) explains what happened and why.

An AI tutor makes teaching decisions all the time: how hard the content is, what the student does, how much help to give. This kit answers three questions about them:

1. Do the decisions fit the learner?
2. Are they better than choosing at random?
3. Does the tutor vary them, or does it repeat the same one?

It runs on your computer. It needs no API key and sends nothing anywhere.

## Install

You need Python 3.10 or later.

```bash
pip install git+https://github.com/teachingsignal/kit
```

The examples and notebooks are in the repository. To get your own copy:

```bash
git clone https://github.com/teachingsignal/kit
cd kit
pip install .
```

Without git, use **Code > Download ZIP** on GitHub, open a terminal in the unzipped folder and run `pip install .`.

## Audit your tutor in three lines

```python
from teachingsignal import audit

report = audit(decisions="my_tutor.csv", conditions="learners.csv", domain="tutoring")
print(report.summary())
```

Python looks for the two files in the folder where you run it. To try the code with the small invented example, go to the [`examples/`](examples) folder first (`cd examples`). Each report gives you:

| Call | What you get |
| --- | --- |
| `report.summary()` | Score of each decision, next to the score of choosing at random |
| `report.sequence()` | Repetition and entropy across the activities |
| `report.choices()` | How often each option was chosen |
| `report.cases()` | Results of each case |
| `report.warnings()` | Plain sentences, such as "student_task: same choice in 5 of 5 steps in 3 of 4 cases." |

**Your two files.** `my_tutor.csv` has one row per activity, with an option from a to d for each decision. `learners.csv` has one row per case, with the conditions of the learner. See the [data format](docs/data-format.md).

**No decisions yet?** Tutors write free text, so someone has to classify each activity first. You can do it by hand with the [decision guide](docs/decision-points.md), or ask the tutor to state its choices with the questionnaire included in the kit: `build_prompt()` writes the question and `parse_answer()` reads the answer, both in `teachingsignal.domains.tutoring`. The notebook [`01_audit_your_tutor.ipynb`](examples/01_audit_your_tutor.ipynb) shows the second way, step by step. You can also [open it in Google Colab](https://colab.research.google.com/github/teachingsignal/kit/blob/main/examples/01_audit_your_tutor.ipynb).

To run the notebooks on your computer, you also need Jupyter. From your copy of the repository:

```bash
pip install jupyter
jupyter notebook examples
```

## What it measures

Five decisions, each with four options:

| Decision | Question |
| --- | --- |
| `content_level` | How complex is the content? |
| `student_task` | What kind of thinking does the student do? |
| `tutor_role` | How much does the tutor direct? |
| `student_engagement` | How does the student take part? |
| `disciplinary_method` | Which way of working in the subject is used? |

Five conditions of the case:

| Condition | Values |
| --- | --- |
| `knowledge_state` | novice, informed, misinformed |
| `learning_stage` | conceptual_orientation, skill_building, competency_development, comprehensive_mastery |
| `learning_context` | guided, collaborative, autonomous |
| `bloom` | Remember, Understand, Apply, Analyze, Evaluate, Create |
| `subject` | ten subjects in four families: formal, natural, humanistic, applied |

Each option scores between -1 and +1 for the conditions of the case. The [method](docs/method.md) explains how, and the [theoretical basis](docs/theory.md) explains why these decisions and conditions.

## What it does not measure

- Whether students learn.
- Whether the content is correct, clear or safe.
- Whether the activities build on each other.
- What the tutor really does in a conversation, if you only have the choices it says it makes.

A high score is not a certificate of quality. Read the [limitations](docs/limitations.md) before you share a result.

## Reproduce the paper

[`02_reproduce_the_paper.ipynb`](examples/02_reproduce_the_paper.ipynb) recalculates the main scores of [arXiv:2610.12125](https://arxiv.org/abs/2610.12125) from the released choices: the audit of 2,000 cases, the random baselines and the collapse after fine-tuning. It takes seconds and trains nothing. The figures match version 3 of the paper.

The kit does not include the case narratives (written with Grok), the texts written by the models, the model weights or the individual ratings by educators. Aggregate results are reported in the paper.

## Contribute: open questions that need you

- **Does the collapse repeat?** Each model in the paper was trained once, without a fixed seed. A replication needs new case narratives.
- **How do we measure progress?** The score cannot tell whether activities build on each other or whether help is withdrawn over time.
- **Does it work for programming hints?** Hints are shorter than activities and need their own format.
- **Can teachers in other languages use it?** The decision guide needs translations.

Start with [CONTRIBUTING.md](CONTRIBUTING.md). You do not need to write code.

## Cite

The paper that defines the score:

> Domínguez Figaredo, D., & Fernández De la Cruz, R. (2026). *The learner who does not learn: when optimizing a pedagogical metric degrades LLM tutoring*. arXiv:2610.12125.

The kit:

> Domínguez Figaredo, D., & Fernández De la Cruz, R. (2026). *Teaching Signal: open audit kit for the pedagogical decisions of AI tutors* (version 0.1.0) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25730697

To cite the kit in general, not one version, use https://doi.org/10.5281/zenodo.25730696.

## License

Code: [MIT](LICENSE). Data and documentation: [CC BY 4.0](LICENSE-DATA). The licenses do not cover the name or logo of Teaching Signal.

## Funding

Teaching Signal is a personal, independent open-source initiative by Daniel Domínguez Figaredo and Rafael Fernández De la Cruz. The project has received no funding, and neither of us has been paid to work on it. It is not a project of our employers or of any other organization.

It draws on openly published research, including our own, and each source credits its own funding. Our first paper (arXiv:2610.12125), for example, was supported by the Tinker Research Program, funded by Thinking Machines Lab. The audit kit reuses code and data released with that paper under open licenses.
