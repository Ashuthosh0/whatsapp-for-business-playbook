# 4. Chat design and people

On a phone call, mistakes fade. In a chat they stay put, and an annoyed customer can scroll up and quote them. A good chat agent is therefore accurate, short, and quick to step aside.

## Start from tasks

Skip the character sketch. Choose two or three tasks and write down the state of the world when each is complete:

- **Take a booking.** The calendar holds the slot. Requires permission to create entries in one calendar.
- **Answer about a product.** The fact came from your fact sheet or catalogue. Requires read access to products.
- **Report on an order.** The status is live, and you checked who was asking. Requires read access to orders.
- **Pass on an enquiry.** The CRM shows a name, a need, a time and an owner. Requires permission to create leads.

If answering from documents is nearly all you want, keep it simple. An [assistant limited to approved content](https://hexpilotai.com/solutions/business-knowledge-assistant) does that without ever touching your orders.

## Checks before the agent speaks

These belong in code. Each message goes through them from top to bottom:

| Check | If yes |
|---|---|
| 1. Have we had this message ID already? | Stop |
| 2. Are they opting out? | Save it, confirm one time, stop |
| 3. Is a colleague dealing with this chat? | Send it to them. The agent says nothing |
| 4. Does it hit a trigger for handing over? | Put it in the inbox |
| 5. None of these? | The agent may answer |

Teams tend to miss number 3. The customer then hears from a person and the agent together, and the two may well quote different prices.

## Make it easy to reply one-handed

- Keep to two or three brief sentences with a single question.
- Offer choices as buttons. The limit is [three, and 20 characters on each](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages).
- Buttons get ignored, so typed answers must work as well.
- Before you act on an address, a size or a date, say it back.
- Customers often split one thought over three messages. Hold on until a few seconds after the latest, and give one answer to all of them.

Some rewrites:

- Not "Hi there! Select one of these 9 options" but "Hi, you've reached the assistant at Harbour Cycles. How can I help?"
- Not "We have logged your query" but "Dev from the workshop has your question and will answer here by 5pm."
- Not "Unrecognised input" but "Sorry, I missed that. Are you asking about a new bike or a repair?"

The first reply should make clear that it is automated. Letting people know they are dealing with an AI system is a subject of [Article 50](https://artificialintelligenceact.eu/article/50/) in the EU AI Act. Besides, customers work it out.

## When it isn't text

Agree what happens to each type before you open. Without a rule, the customer is met with silence.

- **Voice note:** transcribe it, provided you have tested that in the languages your customers speak. If you have not, give it to a person.
- **Photo:** say thanks, attach it to the case, and give it to a person.
- **Document:** give it to a person. Nothing should open it automatically.
- **Location:** use it only for questions about branches or delivery.
- **Sticker or reaction:** leave it unanswered.

## Bringing in a colleague

Under Meta's [policy](https://whatsappbusiness.com/policy/), automation has to come with a route to a human that is prompt, clear and direct. Acceptable routes include a form, a visit to the store, web support, email, phone, or a transfer within the chat. Customers expect the last of these.

**Write down when it happens:**

- They want a person, however they phrase it
- Damage shows in a photo
- They complain, dispute a refund, report an injury or threaten legal action
- The agent's last two answers did not help
- The quantity or value of the order passes a limit you chose
- Your fact sheet is silent on the subject

**Give your colleague a summary like this:**

```
CUSTOMER  Ravi, +91 …, has bought before, order 4417
NEEDS     A new lamp base, the old one is cracked
FACTS     Arrived 3 Dec. We have a photo. Claims allowed for 7 days, still in time.
SO FAR    We said sorry and that someone will confirm a replacement today.
DUE       Answer by 17:00
DEADLINE  Free replies end tomorrow at 11:42
```

Do not leave out the deadline. Miss it and only a template will reach the customer. Keep a utility one on hand, along the lines of "There is news on your request {{1}}."

## Returning the chat to the agent

The agent needs a definite signal before it speaks again. That could be staff marking the chat finished, or 12 hours passing with no message from them. Show which one is in charge, with a label such as "Agent" or "Person" in the inbox. A timer must never drop the agent back into an unresolved complaint.

After closing time, be specific. At midnight, nobody believes "someone will be with you soon". Say "We've closed for today. Meena will answer you after 9am tomorrow".

## Money and proof of identity

- **Paying:** share a link from your payment provider, and never request card details in the chat.
- **Proof of payment:** a screenshot is not enough. Hold on for confirmation from the provider itself.
- **Who is writing:** the number identifies a device, not its user. Before revealing personal details, ask for a postcode or order number.
- **Discounts:** the agent cannot grant them. It gets a list of live offers and the date each one ends.

If your chats are mainly for selling, read [how conversations become orders](https://hexpilotai.com/blog/whatsapp-business-api-ai-chat-sales). If they are mainly problems after a sale, you are really planning [customer support with tickets](https://hexpilotai.com/solutions/ai-customer-support-agent). For [online retail and D2C](https://hexpilotai.com/industries/ecommerce-d2c), it is normally both.

Continue to [the monthly bill](05-the-monthly-bill.md).
