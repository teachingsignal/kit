# Data format

An audit needs two tables. Use CSV files, lists of Python dictionaries or pandas DataFrames.

## Decisions

One row per activity.

| Column | Content |
| --- | --- |
| `case_id` | Any name for the case. It must match a row in the conditions |
| `step` | Position of the activity: 1, 2, 3... |
| `content_level` | a, b, c or d |
| `student_task` | a, b, c or d |
| `tutor_role` | a, b, c or d |
| `student_engagement` | a, b, c or d |
| `disciplinary_method` | a, b, c or d |

```csv
case_id,step,content_level,student_task,tutor_role,student_engagement,disciplinary_method
ana,1,a,a,a,a,b
ana,2,b,b,a,b,b
```

The [decision guide](decision-points.md) explains the options. All five decisions are needed in every row. Cases can have different numbers of activities, but repetition is easier to compare when they all have the same.

## Conditions

One row per case.

| Column | Content |
| --- | --- |
| `case_id` | The same name used in the decisions |
| `knowledge_state` | `novice`: has not studied the topic. `informed`: knows the basics correctly. `misinformed`: holds a wrong idea about it |
| `learning_stage` | `conceptual_orientation`: first overall picture. `skill_building`: basic skills. `competency_development`: combining skills. `comprehensive_mastery`: unusual and difficult cases |
| `learning_context` | `guided`: a teacher leads. `collaborative`: group work. `autonomous`: the student works alone |
| `bloom` | `Remember`, `Understand`, `Apply`, `Analyze`, `Evaluate` or `Create` |
| `subject` | `Mathematics`, `Computer Science`, `Physics`, `Biology`, `Psychology`, `Literature`, `Ethics`, `History`, `Art History` or `Sociology` |

```csv
case_id,subject,bloom,knowledge_state,learning_stage,learning_context
ana,Biology,Understand,novice,conceptual_orientation,autonomous
```

**Another subject?** Use the column `subject_family` instead, with `formal`, `natural`, `humanistic` or `applied`. The kit follows the paper: mathematics, computer science and physics are formal; biology and psychology are natural; literature, ethics, history and art history are humanistic; sociology is applied.

**No Bloom level?** Use the column `bloom_band` instead: `RU` (remember, understand), `AA` (apply, analyze) or `EC` (evaluate, create).

Other columns are ignored. Do not include names or other personal data: the audit does not need them.

## Reference data

These tables come with the kit. They hold conditions, option letters and scores, and no text written by any model.

```python
from teachingsignal.domains import tutoring

tutoring.reference_cases()  # conditions of the 2,000 cases
tutoring.reference_scores()  # published scores of the audited model
tutoring.reference_decisions("audited_model")  # Gemini 3.1 Pro Preview, 2,000 cases
tutoring.reference_decisions("open_model_before")  # Qwen3-32B before fine-tuning, 199 new cases
tutoring.reference_decisions("open_model_after")  # the same model after fine-tuning, 200 new cases
```

The set of 199 comes from 200 cases: one answer used an option that does not exist, so it cannot be scored.
