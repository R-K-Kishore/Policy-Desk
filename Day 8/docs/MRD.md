# Market Requirements Document: PolicyDesk

> Every number below is marked `[MEASURED]` (observed in this repository) or `[ASSUMED]` (pilot target / estimate to validate in staff interviews).

## Problem
Employees waste time digging through scattered policy documents or messaging HR, IT, and Finance for routine rules. Replies are slow (`[ASSUMED]` 15–30 minutes per lookup) and inconsistent across support staff.

## Users
| User | Primary need | Current pain |
| --- | --- | --- |
| Employee | Fast, accurate policy answers with a verifiable source | Must read entire files or wait on chat/email replies |
| Support agent | Fewer repeat questions and properly routed tickets | Answers the same policy questions every day (`[ASSUMED]` 40% of queue) |
| Administrator | Access control, cost limits, and tamper-evident audit logs | No visibility into who queried what, or monthly AI spend |

## Alternatives (including doing nothing)
| Option | Strength | Weakness |
| --- | --- | --- |
| Do nothing | Zero build cost | Lost employee time and inconsistent answers persist |
| Shared folder / static FAQ | Low cost, predictable | Users still scan long pages; no department-level filtering |
| Off-the-shelf SaaS bot | Fast setup | Recurring seat pricing, external data residency, vendor lock-in |
| Build PolicyDesk | Enforces per-department access before ranking; auditable | Engineering, hosting, and model-API costs |

## Product Intent
Give staff cited answers strictly from documents their role and department allow them to read, and let them draft and confirm a support ticket when no answer exists.

## Success Measures
- **Answer quality (pilot):** `[ASSUMED]` At least **60%** of real pilot questions answered with a valid citation (`[MEASURED]` **100%** across **50** offline golden evaluation cases).
- **Ticket deflection:** `[ASSUMED]` **30%** reduction in repeat policy questions to HR/IT/Finance after **1** month.
- **Access isolation:** `[ASSUMED]` **0** answers leaking restricted department content (`[MEASURED]` **0** access leaks in **50** evaluation cases and **136** automated tests).
- **Latency:** `[ASSUMED]` Under **2,000 ms** p95 with a live model (`[MEASURED]` **2.7 ms** p95 offline).

## Stop Conditions
We pause or stop the rollout if any of these occur:
- Fewer than `[ASSUMED]` **40%** of pilot questions receive a correct cited answer after `[ASSUMED]` **2** iteration cycles.
- Any confirmed cross-department or cross-tenant data leak (`[MEASURED]` **0** tolerated).
- Monthly model and hosting cost exceeds `[ASSUMED]` **$50/month** without equivalent support-time savings.

## Interview Questions (to validate assumptions with 5 staff)
1. Walk me through the last time you needed a company rule—where did you look first?
2. How many minutes did it take (`[ASSUMED]` 15–30 min), and how did you verify the rule was current?
3. What would cause you to distrust an automated answer, even if it showed a citation?
