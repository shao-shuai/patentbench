# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A self-contained, electronic sensor device, comprising:
>
> a housing;
>
> a chamber arranged within the housing of the sensor device and configured to receive air from outside of the housing of the sensor device;
>
> a sensor arranged within the housing and configured to measure a characteristic within the chamber;
>
> a fan arranged within the housing in relation to the chamber, the fan configured to clear air from the chamber of the sensor device; and
>
> a controller in communication with the fan and the sensor, the controller configured to operate the fan; and
>
> a transceiver arranged within the housing and configured to wirelessly receive and transmit data, wherein the controller is in communication with the transceiver.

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
