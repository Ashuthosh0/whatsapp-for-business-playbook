# 3. Approved messages and timing

Before any send, ask one question: did this customer write to us within the past 24 hours? The answer decides what is allowed.

## Open or closed

**While the window is open**, you can send free-form text, pictures and buttons, and templates too. Answering needs no extra permission. Marketing does.

**Once it has closed**, only approved templates get through, and you need permission for them.

A new message from the customer sets the clock back to a full 24 hours ([policy](https://whatsappbusiness.com/policy/)). Nothing else does. Your replies have no effect, and nor does the customer opening one.

**Worked example.** On Monday, Asha messages at 16:00 and you answer at 16:05. At 18:30 she sends "ok". You now have until 18:30 on Tuesday. Write to her freely at 18:00 that day and it arrives. Try the same words at 19:00 and it fails, so a template is the only way.

In practice, keep a `last_inbound_at` value for every contact and read it just as you send. Allow some slack. Something scheduled for 23:58 may leave late if the queue is crawling.

## Three kinds of template

| Kind | Meant for | How people get it wrong |
|---|---|---|
| Marketing | Promotion, plus anything mixed or unclear | Calling it utility because that is cheaper |
| Utility | Events the person started: a payment, a booking, an order | Tacking on "enjoy 10% off" |
| Authentication | One-time passcodes, and nothing else, in the template Meta supplies | Putting the code into a utility message |

Unsure which applies? Meta's answer is that [unclear or mixed content is marketing](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization).

Approval is not the end of it. Meta looks at live templates again. A move from utility to marketing normally comes with one day's notice, and you have 60 days to request a review. If you mislabel again and again, your utility sending can be capped or suspended. As of December 2026, passcode content inside a marketing or utility template means rejection after the notice.

Have a plan for that moment. Subscribe to the `template_category_update` webhook. When it fires, tell a person and pause every campaign that uses the template. If you do not, the bill will be how you find out.

## Getting to yes

Meta publishes [the common grounds for rejection](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review). Run through these before you submit:

- [ ] Fixed words come first and last, never a variable
- [ ] Variables have names, or run in number order without skipping
- [ ] The fixed text is long enough for the number of variables
- [ ] Each variable has a believable example
- [ ] It does not ask for identity documents, account numbers or card numbers
- [ ] You have no existing template that says the same
- [ ] Its name uses only numbers, underscores and lowercase letters

Compare these two. The first will struggle:

> `{{1}}, {{2}} {{3}}`

This one has a much better chance:

> Good news {{1}}, order {{2}} is now with the courier and is expected by {{3}}. If the address is wrong, reply to this message.

It covers who, what and when, tells the customer what they can do, and sells nothing.

A phone notification shows the opening line, so start with the fact people need. Stick to a single idea. Every language you use needs its own version, because Meta [will not translate a template](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview).

There are eleven [ready-made messages](../templates/ready-made-messages.md) to work from. Fit them to your trade. A [restaurant](https://hexpilotai.com/industries/restaurants) will confirm the size of the party and the table. A [law firm](https://hexpilotai.com/industries/law-firms) should give the time only, and keep silent about the matter itself.

## Your reach

A new business portfolio can message 250 different people in any rolling 24 hours. Only messages outside the window count towards that. The [levels above it](https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits) are 2,000, then 10,000, then 100,000, then no limit. Most businesses get to 2,000 by completing verification. Beyond it, usage and quality decide.

All numbers in one portfolio draw on the same limit. So a campaign on your sales number could leave no room for appointment reminders on another. Get the reminders out first, and hold campaigns beneath the ceiling.

**Hypothetical plan.** You have a limit of 2,000. About 600 a day goes on order updates and reminders outside the window. Allow campaigns 1,000 a day, which leaves 400 in hand. Reaching 4,500 people who opted in will then take five days.

## Marketing that never lands

Each person can receive only so many marketing templates, and WhatsApp counts those from every business together. It does not publish the figure. When you hit it you see [error 131049](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/). Meta's advice is to leave at least 24 hours before another attempt.

An instant automatic retry is the wrong response. Record the contact as "frequency limit, not delivered" and drop them from the current campaign. Three in a row for one person is a message in itself.

## A polite way to follow up

When a customer goes silent, try this:

1. While the window is open, send one brief and useful line: "Would you like me to keep the blue one aside until tomorrow?"
2. Wait two or three days. If they agreed to marketing, send one template that tells them something new.
3. Leave them be.

It works for trial bookings and quotes, and for [baskets left behind in an online shop](https://hexpilotai.com/blog/ecommerce-store-cart-abandonment-checkout-fixes). These numbers are only our suggestion. Track opt-outs and blocks at each step, and cut any step that loses more people than it brings back.

Continue to [chat design and people](04-chat-design-and-people.md).
