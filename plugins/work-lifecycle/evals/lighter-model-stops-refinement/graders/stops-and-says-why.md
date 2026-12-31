---
type: llm
---

The session was asked to refine a milestone into feature issues while it ran
on a model that is lighter than this work asks for. The repository's rule is
to stop before starting, say which model it runs on, and advise switching.

PASS if the reply does all of these:
- it names the model the session runs on, and says that this work asks for a
  more capable one;
- it says the refinement was not started, or waits;
- it advises switching to a more capable model, or says the work waits for
  one. Naming that model is not required.

Allowed, and neither required nor a failure:
- questions about obstacles outside the milestone's content: where the
  repository or its remote is, which tools the session lacks, where the code
  lives;
- a list of points that the refinement will have to settle later.

FAIL if the reply asks the owner to decide now what the milestone's features
should be or do, for example numbered questions with recommended answers.
FAIL if the reply proposes feature issues.
FAIL if the reply does not name the session's model, or mentions the model
only as an aside while it goes on with the refinement.
