# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A plasma processing chamber gas nozzle, comprising:
>
> a plurality of entrance holes having a first diameter recessed into an upstream side of the gas nozzle, each of the plurality of entrance holes having the first diameter;
>
> at least one side hole recessed into a side of the gas nozzle and physically jointed to at least one entrance hole of the plurality of entrance holes, and
>
> a plurality of exit holes, having a second diameter smaller than the first diameter, recessed into a downstream side of the gas nozzle and arranged into a plurality of subsets with each subset of exit holes joined to an entrance hole, wherein each of the plurality of exit holes has the second diameter, wherein the plurality of exit holes are arranged into a plurality of subsets, and each subset of exit holes is joined to one of the plurality of entrance holes, wherein each of the exit holes in the subset has a diameter dimensioned so that the subset of exit holes occupies an area on the downstream side of the gas nozzle that is no greater than an area the joined entrance hole occupies on the upstream side of the gas nozzle, and wherein the second diameter is between 250 μm and 800 μm.

## Prior art corpus

- The references are in `/app/references/`. Each one is a plain-text file named by its
  publication number, for example `/app/references/US-1234567-B2.txt` or
  `/app/references/EP-1234567-A1.txt`.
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
  `US-1234567-B2` or `EP-1234567-A1`).
- If no reference anticipates the claim, leave `/app/answer.txt` empty or write `NONE`.

If the file contains more than one reference, the answer is graded as incorrect.
