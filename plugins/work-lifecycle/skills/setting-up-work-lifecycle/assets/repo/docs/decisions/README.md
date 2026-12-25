# Decision records

One file per decision that shapes the system and would be costly to reverse, numbered in the order they were taken: `NNNN-short-title.md`.

What a record decided stays as it was accepted. A decision that is reversed or replaced gets a new record that supersedes the old one, and the old one's status names it.

A record's wording may be corrected after it is accepted, so that it says what was decided more exactly. Most records are drafted by an agent from what the owner said, and such a draft can carry a decision and miss its nuances. Each correction needs the owner's approval. It adds a `Reworded` line under the record's status, with the date, what changed and where the owner approved it; git keeps the earlier wording.

Each record has the same sections: status, context, the options that were considered, the decision, and its consequences. Where a line rests on what the owner said, it quotes the source; everything else is the reasoning of whoever wrote the record, and says so.

| Record | Decision | Status |
|---|---|---|
