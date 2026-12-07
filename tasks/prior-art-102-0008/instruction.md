# Prior Art Search: Find the Best 35 U.S.C. § 102 Reference

You are a patent examiner. Search a closed set of prior art references and find the
**single best reference that anticipates** the claim below under 35 U.S.C. § 102.

## Claim under examination

> 1. A method for controlling a plurality of wind turbines, the method comprising:
>
> for each wind turbine in the plurality of wind turbines:
>
> providing a model which relates a plurality of wind turbine operation parameters to each other,
>
> measuring each of the wind turbine operation parameters in the model to obtain corresponding measured wind turbine operation parameter values, and
>
> providing for one of the wind turbine operation parameters an estimated wind turbine operation parameter value, said estimated wind turbine operation parameter value being based on:
>
> the model, and
>
> the measured wind turbine operation parameter values corresponding to the plurality of wind turbine operation parameters except for the wind turbine operation parameter for which an estimated wind turbine operation parameter value is provided,
>
> providing a reliability parameter value for the wind turbine based on a difference value, said difference value being a difference between:
>
> the estimated wind turbine operation parameter value, and
>
> the measured wind turbine operation parameter value corresponding to the wind turbine operation parameter for which the estimated wind turbine operation parameter value is provided,
>
> controlling the plurality of wind turbines based on the corresponding plurality of reliability parameter values.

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
