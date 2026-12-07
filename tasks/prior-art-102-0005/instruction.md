# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A computer-implemented method comprising:
>
> initializing, by a personal information manager, a controller database, wherein the controller database serves as a privacy service contract between a data subject, a data controller, and at least one data processor, wherein initializing the controller database further comprises defining a plurality of events, and wherein the personal information manager operates the data controller;
>
> storing, by the personal information manager, in the controller database, a plurality of personal information from the data subject;
>
> registering, by the personal information manager, the at least one data processor to perform a first event of the plurality of events;
>
> receiving, by the personal information manager, an event request to perform the first event;
>
> validating, in response to receiving the event request, the at least one data processer by verifying the data subject provided consent to perform the first event; and
>
> performing, by the personal information manager, in response to validating the at least one data processor, the first event.

## Prior art corpus

- The references are in `/app/references/`. Each one is a plain-text file named by its
  publication number, for example `/app/references/US-1234567-B2.txt`.
- Each file has the front-page data (title, dates, inventors, assignee), the abstract,
  the full description and the claims. Drawings are not included. Use what the text
  says about the figures.
- Assume every reference in the folder came before the claim's effective filing date
  and is available as prior art. Judge only whether the reference anticipates the claim.

## Rules

- Use only your built-in tools (for example, listing, searching and reading files) on the
  files in `/app/references/`. Do not use the internet, web search, or outside patent
  databases.
- A reference anticipates the claim only if it discloses **every** limitation of the
  claim, arranged as claimed, either explicitly or inherently. Read the claim terms under
  their broadest reasonable interpretation, consistent with ordinary meaning.
- You may submit **at most one** reference.
- If no reference in the folder anticipates the claim, submit nothing.

## Output

Write your answer to `/app/answer.txt`:

- If you found an anticipating reference, write **only** its publication number on a
  single line, in the same form as the file name without `.txt` (for example
  `US-1234567-B2`).
- If no reference anticipates the claim, leave `/app/answer.txt` empty or write `NONE`.

If the file contains more than one reference, the answer is graded as incorrect.
