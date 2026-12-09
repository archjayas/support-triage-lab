# Sample tickets

These are the 20 synthetic tickets in `data/tickets.json`. Nimbus Notes is a hypothetical app, so these tickets describe invented problems with an app that does not exist. Each one is written from the point of view of one of its users. The expected labels come from `data/golden.json`, which the evaluation uses for scoring.

Use the **#** column with the CLI commands. For example, `python -m app.answer --ticket 17` runs ticket T-017.

## All tickets

| # | ID | Message | Expected category | Expected priority | Needs human | In help center |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | T-001 | I forgot my password. Where does the reset email go? | sign_in | low | no | yes |
| 2 | T-002 | The password reset link I got yesterday says it expired. Can I request another? | sign_in | low | no | yes |
| 3 | T-003 | My laptop notes are not showing on my tablet even though I edited them this morning. | sync | medium | no | yes |
| 4 | T-004 | A note has been stuck on pending sync for an hour. What should I try? | sync | medium | no | yes |
| 5 | T-005 | I was charged for Plus. How do I find the receipt and cancel next month? | billing | medium | no | yes |
| 6 | T-006 | Does canceling my yearly plan remove Plus access immediately? | billing | low | no | yes |
| 7 | T-007 | I accidentally shared a note link publicly. How can I turn it off? | sharing | medium | no | yes |
| 8 | T-008 | Can my colleague read a note without being able to edit it? | sharing | low | no | yes |
| 9 | T-009 | How do I download all of my notes before switching apps? | export | low | no | yes |
| 10 | T-010 | My export is a zip. Are attachments included in it? | export | low | no | yes |
| 11 | T-011 | I got a new phone. Will my Nimbus Notes subscription work there too? | mobile | low | no | yes |
| 12 | T-012 | Nimbus Notes keeps closing on my phone. I updated it and restarted, but it still crashes. Please help. | mobile | high | yes | yes |
| 13 | T-013 | Can I edit notes on a flight with no Wi-Fi, and will they upload later? | offline_mode | low | no | yes |
| 14 | T-014 | Can I make edits offline and have them upload after I reconnect? | offline_mode | low | no | yes |
| 15 | T-015 | I want to erase my account and all my notes permanently. Where is that setting? | account_deletion | medium | no | yes |
| 16 | T-016 | If I delete my account, is my app store subscription canceled too? | account_deletion | medium | no | yes |
| 17 | T-017 | Your app deleted my project and I have a deadline in an hour. This is unacceptable. Restore it now! | other | high | yes | no |
| 18 | T-018 | I was charged twice today and need the duplicate charge refunded immediately. This is really upsetting. | billing | high | yes | no |
| 19 | T-019 | Can I recover the exact text of a note I deleted six months ago? It is not in my account now. | other | medium | yes | no |
| 20 | T-020 | Do you support signing in with a hardware security key, and how do I enroll one? | other | low | yes | no |

**In help center** means the Nimbus Notes help articles contain enough information to answer the ticket. Tickets marked **no** should go to a person.

## Example output from a live run

This is one run of `python -m app.answer --ticket 3` on the sample ticket "My laptop notes are not showing on my tablet even though I edited them this morning." Model output changes between runs, so your result may differ in wording and labels.

```text
Ticket T-003 · sync · high
Confidence: high
Sources: sync.md, offline-mode.md

Draft reply:

Hello,

If your edited notes on your laptop are not showing on your tablet, please ensure both devices are online and the Nimbus Notes app is open to allow syncing. Keep the app open briefly after editing to let changes upload. Also, verify that you are signed in with the same account on both devices. If some notes remain pending sync, try restarting the app while connected to Wi-Fi.

Avoid editing the same note simultaneously on multiple offline devices, as this can cause syncing conflicts. Leaving the app open online until all pending changes finish syncing helps keep your notes up-to-date across devices.

If you continue to experience issues after these steps, please let us know your device types and app versions so we can assist further.

References: sync.md, offline-mode.md

Human review required: triage requested human review
```

This run's triage marked the ticket for human review and gave it high priority. The golden labels for T-003 are medium priority and no human review, so this run differs from the expected labels. The draft itself cites the right help articles.
