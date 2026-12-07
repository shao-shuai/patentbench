# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A method comprising:
>
> (A) at a device, using a first receiver module to wirelessly receive a first signal from a first object, at a first time, the first signal comprising a first identifier representing an identity of the first object;
>
> (B) at a device, using a processor module to store a second identifier representing at least one of an identity of the device and an identity of a first user, wherein the device and the first object are distinct from each other;
>
> (C) at the device, at a second time, using the processor module to determine that the device is in proximity to the first object;
>
> (D) using a first transmitter module to wirelessly transmit a third signal comprising the first identifier, and a fourth signal comprising the second identifier, to a remote server, in response to determining that the device is in proximity to the first object;
>
> (E) at a first sensor module that is external to the device, at a third time after the second time, sensing a first value of a first physiologic parameter of the first user;
>
> (F) at the first sensor module, using a second transmitter module to transmit a fourth fifth signal comprising first physiologic data representing the first value of the first physiologic parameter to the device;
>
> (G) at the device, using a second receiver module to receive the fifth signal representing the first physiologic data;
>
> (H) at the device, after determining that the device is in proximity to the first object, using a third transmitter module to wirelessly transmit a sixth signal comprising the first physiologic data to the remote server; and
>
> (I) at the device, receiving a subsequent action signal comprising feedback derived from the first physiologic data.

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
