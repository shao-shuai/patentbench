# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A microelectronic device comprising:
>
> one or more integrated circuit (IC) die;
>
> a substrate coupled to the one or more IC die, wherein sidewalls of the substrate define at least in part a first recess structure which extends from a first side of the substrate and only partially toward a second side of the substrate opposite the first side, wherein first input/output (IO) contacts of a first hardware interface are disposed at a bottom portion of the first recess structure, the first IO contacts coupled to the one or more IC die, wherein the first recess structure extends through one or more metallization layers of the substrate, wherein other sidewalls of the substrate define at least in part a second recess structure which extends from the second side of the substrate and only partially toward the first side of the substrate, and wherein the first recess has a first lateral width, the second recess has a second lateral width, and the second lateral width is different than the first lateral width;
>
> a first circuit component coupled to the substrate, wherein the first circuit component is disposed at least in part in the second recess structure; and
>
> a second hardware interface comprising second IO contacts disposed on the substrate, the second IO contacts to couple the microelectronic device to another device.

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
