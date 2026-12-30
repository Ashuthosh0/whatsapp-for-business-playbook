# WhatsApp for Business Playbook

A practical guide to WhatsApp business automation: talking to customers through the WhatsApp Business Platform (the API) while keeping their goodwill, your messages and your budget intact. Owners will find help with the first decision, which is whether to leave the free app at all. Developers will find help joining up an agent, a team inbox and a CRM. Working code, message templates, consent scripts and a launch sign-off are included.

This playbook is looked after by [HexPilot AI](https://hexpilotai.com), a builder of [WhatsApp systems for clinics, shops and service firms](https://hexpilotai.com/solutions/whatsapp-business-automation).

## Is it time to leave the free app?

Tick any that describe you. Two ticks or more, and the platform makes sense.

- One number has to be answered by several people, not just one or two.
- Messages must be triggered by, or passed to, other software: a CRM, a booking diary, an order system.
- Reminders and updates are so frequent that people forget to send them.

Suppose instead that one person handles thirty chats a day on a single phone. Then the free WhatsApp Business app is still right for you. Give it labels, quick replies and an away message, and revisit this page later.

## Chapters

1. [Which WhatsApp product?](docs/01-which-whatsapp-product.md) Whether you need the API, and what moving would change.
2. [Permission and stopping](docs/02-permission-and-stopping.md) Whom you may write to, and the proof you should hold.
3. [Approved messages and timing](docs/03-approved-messages-and-timing.md) What may go out, at which moment, and why Meta says no.
4. [Chat design and people](docs/04-chat-design-and-people.md) The agent's duties, and the point where a colleague takes over.
5. [The monthly bill](docs/05-the-monthly-bill.md) How to forecast a month, and which costs move it.
6. [Receiving and launching](docs/06-receiving-and-launching.md) How to stop messages going missing or going twice.

Take these and adapt them:

- [Ready-made messages](templates/ready-made-messages.md): 11 templates, each with its category and example values
- [Consent scripts](templates/consent-scripts.md): what to say on forms, at the counter and by phone, and what to record
- [Launch sign-off](templates/launch-signoff.md): complete it before a customer sees anything
- [Bill estimator](examples/bill_estimator.py): plain Python that prices a month, category by category
- [Inbound messages](examples/inbound_messages.py): plain Python that checks signatures, drops repeats and spots people who want to stop

## Principles we keep coming back to

1. **The account is yours.** Register the templates, the number and the business portfolio to your company, never to a supplier.
2. **Consent is a record.** Save the time, the source and the exact words. If you cannot produce a tick later, it did you little good.
3. **Look it up or leave it out.** Delivery dates, stock and prices come from a live source. The agent does not guess at them.
4. **Each template does one thing.** Slip an offer into a delivery notice and the notice becomes marketing.
5. **Save, answer 200, then act.** Repeated messages come from handlers that dawdle.
6. **People stay within reach.** One message should be enough to get a human, and customers should know that.

## The path of an incoming message

```mermaid
flowchart LR
  A[Customer writes] --> B[Receiver: check signature, keep one copy]
  B --> C{Kind of message}
  C -->|Wants to stop| D[Save the opt-out, confirm one time]
  C -->|Covered by our facts| E[Give the approved answer]
  C -->|Needs order or diary| F[Look it up live]
  C -->|Unhappy, media, unclear| G[Pass to staff inbox]
  E --> H{Inside 24 hours?}
  F --> H
  H -->|Yes| I[Reply in your own words]
  H -->|No| J[Send a template if they opted in]
```

Put your effort into two of these routes. The first is stopping, since a number that ignores it loses its good standing. The second is reaching a person, which Meta makes compulsory.

## Limits at a glance

We checked these in December 2026. The chapter shown for each has the source.

| Limit | What it covers | Chapter |
|---|---|---|
| 24 hours | How long after a customer's latest message you may still write freely | [3](docs/03-approved-messages-and-timing.md) |
| 250 people in any rolling 24 hours | How many a new business can reach outside that window | [3](docs/03-approved-messages-and-timing.md) |
| 3 buttons of 20 characters or fewer | Reply buttons a single message can hold | [4](docs/04-chat-design-and-people.md) |
| 1,000 a month | Service messages each business number sends free | [5](docs/05-the-monthly-bill.md) |
| 7 days at most | The time Meta spends retrying a webhook that failed | [6](docs/06-receiving-and-launching.md) |

## Traps, and ways round them

- **Unofficial automation tools.** Your number may be banned and its history lost with it. Go through Meta's platform, on your own or with a provider.
- **Labelling an old contact list "opted in".** Expect to be blocked and reported, and to have your limits cut. Write only to people whose opt-in is on record.
- **Resending failed marketing straight away.** That person simply gets another failure. Leave it for 24 hours or longer, or take them off the send.
- **Celebrating deflected chats.** An unhappy customer who gave up looks like a success. Measure results: answered, booked, paid, passed to staff.
- **Trusting a price article from 2025.** Service messages, and utility messages inside the window, are no longer free across the board. Go by today's rate card.

## Go deeper

Articles from our site:

- [Indian WhatsApp charges in rupees](https://hexpilotai.com/blog/whatsapp-business-api-pricing-india)
- [Quick replies, and why conversations fade without them](https://hexpilotai.com/blog/whatsapp-business-api-ai-chat-sales)
- [How TRAI, DLT and DPDP affect texts, calls and WhatsApp](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp)
- [Fewer returns through cash-on-delivery checks](https://hexpilotai.com/blog/cod-confirmation-rto-reduction-d2c)
- [Admissions questions at coaching institutes](https://hexpilotai.com/blog/coaching-institute-admissions-automation)
- [Getting property buyers in India to a site visit](https://hexpilotai.com/blog/real-estate-lead-qualification-india-site-visits)
- [A glossary covering BSP, DLT, template and similar terms](https://hexpilotai.com/glossary)

Straight from Meta: [what messages cost](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), [how templates are categorised](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization), [how many people you can message](https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits) and the [policy for business messaging](https://whatsappbusiness.com/policy/).

Notes by trade: [e-commerce and D2C brands](https://hexpilotai.com/industries/ecommerce-d2c), [food and dining](https://hexpilotai.com/industries/restaurants), [salons and beauty](https://hexpilotai.com/industries/salons-spas), [tutors and training](https://hexpilotai.com/industries/education-coaching), [fitness clubs](https://hexpilotai.com/industries/gyms-fitness).

## Corrections

The facts were checked in December 2026, and Meta revises its rules and rates several times each year. If something has moved on, please raise an issue with a link to the page that shows it.

## The people behind it

HexPilot AI, an automation agency, has its base in India and serves teams all over the world. That includes [WhatsApp projects around India](https://hexpilotai.com/locations/india/whatsapp-automation). You can put all of this into practice on your own. Should you want someone to look it over, [write to us about your chats](https://hexpilotai.com/contact).

Neither WhatsApp nor Meta endorses this playbook, which is independent of both.

## Licence

MIT covers the code. CC BY 4.0 covers the writing and the templates. [LICENSE.md](LICENSE.md) has the details.
