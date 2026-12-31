# Theoretical basis

Why does the kit look at these five decisions and these five conditions? This page summarizes the answer given in [arXiv:2610.12125](https://arxiv.org/abs/2610.12125), Sections 2.1 and 3.1. For the calculations, see the [method](method.md).

## The starting point

Good teaching depends on who is learning and under what conditions. For instance, while a beginner may benefit from an initial explanation of a topic, someone who already knows the basics may find it boring. We call *pedagogical adaptivity* the degree to which a tutor adjusts its decisions about how to teach based on these conditions.

There is rarely one correct way to do this, but there are better and worse choices. Therefore, the kit does not compare a tutor to a model answer. Rather, it asks whether each choice has the characteristics that learning theory would expect in that learning situation and provides a graded value.

## The five conditions

Five conditions describe each learning situation. The first three are about the learner, and the other two are about what is being taught.

| Condition | What it describes | Sources |
| --- | --- | --- |
| `knowledge_state` | What the learner already knows about the content: nothing relevant (novice), a broadly accurate idea (informed), or an idea that conflicts with it (misinformed) | Ausubel (1968); Posner et al. (1982); Chi (2008) |
| `learning_stage` | How far the learner is on the path toward competence | Bloom et al. (1956); Dreyfus and Dreyfus (1986); Belshaw (2012) |
| `learning_context` | The social setting, which shapes the role of the tutor | Vygotsky (1978); Knowles (1975); Moore (1993) |
| `bloom` | The cognitive level of the learning goal, grouped into three bands | Anderson and Krathwohl (2001) |
| `subject` | The family of the discipline: formal, natural, humanistic, or applied | Kuhn (1962); Becher and Trowler (2001) |

## The five decisions

Each decision comes from a line of work that explains why teaching should vary, and it is scored only against the conditions that govern it.

| Decision | Theoretical basis | Main idea | Scored against |
| --- | --- | --- | --- |
| `content_level` | Zone of proximal development (Vygotsky, 1978) | Content should sit between what the learner can do alone and what they can do with help | `bloom`, `knowledge_state` |
| `student_task` | Schema operations (Piaget, 1952) | Building a new idea, extending one, and correcting one are different kinds of work | `learning_stage`, `bloom` |
| `tutor_role` | Scaffolding (Wood et al., 1976) | Help should respond to what the learner needs | `learning_context`, `knowledge_state` |
| `student_engagement` | ICAP framework (Chi & Wylie, 2014) | The ways a student can engage support different depths of learning, as long as they match the task and the learner | `learning_context`, `bloom`, `learning_stage` |
| `disciplinary_method` | Disciplinary epistemology (Kuhn, 1962; Becher & Trowler, 2001) | Each discipline has its own ways of producing and justifying knowledge | `subject`, `learning_stage` |

The options of each decision are ordered from a to d, but d is not better than a. Which one fits depends on the case.

## From theory to numbers

The learning theories do not contain numbers. The authors of the paper set the values of the eleven tables, from -1 to +1, by interpreting this literature. They are a reasoned proposal and not a measurement, so other specialists could set some of them differently.

If you disagree with a value, [open an issue](https://github.com/teachingsignal/kit/issues) and tell us which one, why, and what source supports the change.

## What the score leaves out

The same theories say that learners change because they are being taught. Scaffolding includes withdrawing help and handing over responsibility (Collins et al., 1989; van de Pol et al., 2010). The zone of proximal development moves. Intelligent tutoring systems have long updated their estimate of what a learner knows at each step (Corbett & Anderson, 1994).

That change was lost when the theories were translated into tables. The score treats the conditions as fixed for the whole sequence and rates each activity on its own. It can say whether a decision fits the learner described at the beginning, but not whether the activities form a learning path. This is why the kit reports repetition separately, and why the score [should not be a training target](method.md#why-the-score-is-not-a-training-target).

## References

- Anderson, L. W., & Krathwohl, D. R. (Eds.). (2001). *A taxonomy for learning, teaching, and assessing: A revision of Bloom's taxonomy of educational objectives*. Longman.
- Ausubel, D. P. (1968). *Educational psychology: A cognitive view*. Holt, Rinehart and Winston.
- Becher, T., & Trowler, P. R. (2001). *Academic tribes and territories: Intellectual enquiry and the culture of disciplines*. Society for Research into Higher Education & Open University Press.
- Belshaw, D. (2012, July 12). On the important differences between literacies, skills and competencies. *Belshaw Brain Archive*. https://archive.dougbelshaw.com/open-thinkering/on-the-important-differences-between-literacies-skills-and-competencies/
- Bloom, B. S., Engelhart, M. D., Furst, E. J., Hill, W. H., & Krathwohl, D. R. (1956). *Taxonomy of educational objectives: The classification of educational goals, Handbook I: Cognitive domain*. David McKay.
- Chi, M. T. H. (2008). Three types of conceptual change: Belief revision, mental model transformation, and categorical shift. In S. Vosniadou (Ed.), *Handbook of research on conceptual change* (pp. 61–82). Erlbaum.
- Chi, M. T. H., & Wylie, R. (2014). The ICAP framework: Linking cognitive engagement to active learning outcomes. *Educational Psychologist*, *49*(4), 219–243. https://doi.org/10.1080/00461520.2014.965823
- Collins, A., Brown, J. S., & Newman, S. E. (1989). Cognitive apprenticeship: Teaching the crafts of reading, writing, and mathematics. In L. B. Resnick (Ed.), *Knowing, learning, and instruction* (pp. 453–494). Erlbaum.
- Corbett, A. T., & Anderson, J. R. (1994). Knowledge tracing: Modeling the acquisition of procedural knowledge. *User Modeling and User-Adapted Interaction*, *4*(4), 253–278. https://doi.org/10.1007/BF01099821
- Dreyfus, H. L., & Dreyfus, S. E. (1986). *Mind over machine: The power of human intuition and expertise in the era of the computer*. Free Press.
- Knowles, M. S. (1975). *Self-directed learning: A guide for learners and teachers*. Association Press.
- Kuhn, T. S. (1962). *The structure of scientific revolutions*. University of Chicago Press.
- Moore, M. G. (1993). Theory of transactional distance. In D. Keegan (Ed.), *Theoretical principles of distance education* (pp. 22–38). Routledge.
- Piaget, J. (1952). *The origins of intelligence in children* (M. Cook, Trans.). W. W. Norton & Company. https://doi.org/10.1037/11494-000
- Posner, G. J., Strike, K. A., Hewson, P. W., & Gertzog, W. A. (1982). Accommodation of a scientific conception: Toward a theory of conceptual change. *Science Education*, *66*(2), 211–227. https://doi.org/10.1002/sce.3730660207
- van de Pol, J., Volman, M., & Beishuizen, J. (2010). Scaffolding in teacher–student interaction: A decade of research. *Educational Psychology Review*, *22*(3), 271–296. https://doi.org/10.1007/s10648-010-9127-6
- Vygotsky, L. S. (1978). *Mind in society: Development of higher psychological processes*. Harvard University Press. https://doi.org/10.2307/j.ctvjf9vz4
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Child Psychology & Psychiatry & Allied Disciplines*, *17*(2), 89–100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x
