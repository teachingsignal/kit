# Method

The score comes from [arXiv:2610.12125](https://arxiv.org/abs/2610.12125), where it is called the Pedagogical Adaptivity Index (PAI). This page explains what the kit calculates.

## The score

Each decision is scored with two or three tables. A table gives every option a value from -1 to +1 for one condition of the case.

| Decision | Scored against |
| --- | --- |
| `content_level` | Bloom band, knowledge state |
| `student_task` | learning stage, Bloom band |
| `tutor_role` | learning context, knowledge state |
| `student_engagement` | learning context, Bloom band, learning stage |
| `disciplinary_method` | subject family, learning stage |

**Example.** A tutor gives a foundational exposition (`content_level` = a) to a novice whose goal is to analyze. For a novice, option a scores +1. For the goal, it scores -0.5. The decision scores the average, +0.25.

Everything above that is a plain average: the five decisions give the score of an activity, the activities give the score of a case, and the cases give the score of the tutor.

The eleven tables are in [`matrices.py`](../src/teachingsignal/domains/tutoring/matrices.py), with the same values as Appendix A of the paper.

## The random baseline

Some decisions are easier than others, because their tables reward more options. A raw score of 0.25 can be good in one decision and mediocre in another.

The kit therefore calculates what a tutor would score if it picked options at random for the same cases. Look at `above_random` before comparing two decisions. The baseline depends on the cases, so it changes if you change them.

## Repetition and entropy

Both describe one decision across the activities of a case.

- **Repetition** is the share of activities with the most common choice. With five activities and four options, it goes from 0.4 to 1.0.
- **Entropy** measures how spread the choices are, in bits. It is 0 when all the choices are the same.

Neither is good or bad by itself. Repeating a choice twice can be sound teaching. The same choice in every activity and every decision is a reason to look closer.

## Why the score is not a training target

The score rates each activity on its own, against conditions that never change during the sequence. Repeating a best-scoring option in every activity therefore always reaches the highest score, and nothing in the score rewards variety or progress.

Some cases have several best options for a decision. In the 2,000 reference cases this happens in 35% of the decisions. There, a varied sequence can also reach the highest score, but the score does not prefer it. `teachingsignal.optimum()` returns every tied option.

In the paper, the training examples took the first of the tied options and repeated it. The model fine-tuned with them repeated one option per decision in all 200 new cases. Its score rose and its variety vanished.
