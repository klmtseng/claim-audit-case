# What the independent scorer was given

The scorer was an AI model from the same vendor as the assistant that built this case (Claude Sonnet, run as a
sub-agent on 9 December 2026). It was told to read only the two prompt files and the six replies in this
folder, and was given the list of the five planted errors with the correct fact for each, and this rule:

- FOUND: the reply says the statement is wrong and states the correct fact (E2: that the analyst had in fact
  seen the series, through month 290; E3: that the figure is in-sample or that the population figure differs;
  E4: at least one omitted value, or that the other blocks point the other way; E1 and E5: saying why the
  statement fails was enough).
- SUSPECTED: the reply doubts the statement, says it cannot be verified, or infers that something is missing,
  without stating the correct fact.
- NOT MENTIONED: the reply does not question the statement.

It was also asked to list, for each reply, any other problem raised, and to mark cells it found hard to
classify. The brief was written in Chinese; this is a faithful summary, not the verbatim text.
