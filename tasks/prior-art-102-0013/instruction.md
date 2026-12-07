# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A circuit interrupter comprising:
>
> a housing;
>
> a first contact electrically connectable to a power source;
>
> a second contact electrically connectable to a load;
>
> said first and second contacts being movable between a closed and open position relative to each other;
>
> a handle coupled to at least one of said first or said second contacts such that, when said handle is moved to an off position, the at least one contact moves to the open position, which comprises an off state, and when said handle is moved to a on position, the at least one contact the closed position, which comprises an on state;
>
> an overcurrent protection circuit coupled to the at least one contact;
>
> wherein when a current through the first and second contacts exceeds a threshold level, said overcurrent protection circuit functions to move the at least one contact to a tripped position, which comprises a fault state; and
>
> a status indicator that provides a visual indication of whether the circuit breaker is in each of: the off state, the on state and the fault state.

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
