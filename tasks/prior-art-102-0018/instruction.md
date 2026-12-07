# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. An electric power system of a vehicle, comprising:
>
> a high-voltage battery;
>
> a first power line, which is connected to the high-voltage battery;
>
> an electric power converter, which converts a direct-current electric power and an alternating-current electric power;
>
> a second power line, which is connected to a direct-current input-output side of the electric power converter;
>
> a first voltage converter, which converts a voltage between the first power line and the second power line;
>
> a condenser, which is arranged on the second power line;
>
> a second voltage converter, which is connected in parallel with the first voltage converter to the first power line; and
>
> a drive circuit, which drives a switching element of the second voltage converter; wherein
>
> the second power line and the drive circuit are connected by a third power line, and
>
> the drive circuit consumes electric power supplied from the second power line via the third power line to operate.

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
