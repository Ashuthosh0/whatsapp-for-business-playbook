# 2. Permission and stopping

Consent does three jobs at once: it keeps you lawful, it keeps you welcome, and it keeps your messages arriving. Skip it and people block you. Your quality rating drops, and your sending limit follows. Treat this chapter as general information, checked in December 2026, and not legal advice.

## Meta's own conditions

Two pages set them out: the [guidance on opt-in](https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in) and the [Business Messaging Policy](https://whatsappbusiness.com/policy/). In short:

- **Hold both the number and the opt-in.** Finding a phone number on an invoice gives you only the first.
- **Say plainly that they are agreeing to messages.** Burying it in your general terms does not count.
- **Give your business name.** "Selected partners" fails that test.
- **Act on all requests to stop.** The channel and the choice of words make no difference.
- **Obey the law where you are.** Meta's conditions are a floor.

You are allowed a general opt-in that leaves WhatsApp unnamed. Naming it is the safer choice and the more considerate one.

## Ask about each purpose

| Permission | What it lets you send |
|---|---|
| Service | News about the booking, order or request in hand |
| Marketing | Launches, offers and nudges to buy again |
| Calls | Phone calls. Ask on its own, since many countries have specific rules |

Wanting to know when a parcel arrives is not the same as wanting your spring sale. Does your form use a single box for everything? Change it. The [consent scripts](../templates/consent-scripts.md) give you wording to start from.

## Good moments to ask

| Moment | Do | Avoid |
|---|---|---|
| Booking or paying online | Put an empty tick box next to the phone number | A box that arrives already ticked |
| At the till | Show a QR code that starts a chat, and print what people will receive | Letting staff key in numbers "to be quick" |
| On the phone | Read out a set question and log the reply | Keeping no note of what was said |
| Mid-chat | "Want a message once it's back on the shelf?" | Assuming that no answer means yes |
| On paper | Have them sign beside your business name | Losing the sheet. Scan it |

When someone writes to you first, that starts a service conversation and you are free to reply. It does not put them on your campaign list.

Forms are where consent most often falls down. If yours takes a number and asks nothing, repair it at the same time as [what happens after the form is sent](https://hexpilotai.com/blog/website-lead-capture-forms-chat-follow-up).

## What to write down

One yes/no field on the contact is not enough. Give each purpose its own row for each person:

```
phone_e164       +15550001111
purpose          marketing
status           granted        (later perhaps: withdrawn)
wording_version  web-checkout-v3
source           checkout page
captured_at      2026-12-04T10:22:08Z
evidence         id of the submitted form
withdrawn_at     blank unless they withdraw
```

Archive the complete wording behind every version number, and never throw it away. A record saying someone accepted v3 proves nothing if v3 has been lost.

Merging lists is a danger point. An old yes must not replace a later no. Go with whichever decision is newest. Where the order is unclear, assume they withdrew. Weak [links between the CRM and your other tools](https://hexpilotai.com/solutions/workflow-automation) often cause this mistake.

## Hearing "no" in every form

Few customers send the official keyword. You will see "not interested", "pls stop these", or a furious line in some other language. Use four nets, one behind the other:

1. **Code catches exact words.** List "unsubscribe", "stop" and their equivalents in each language your customers speak. Our [inbound example](../examples/inbound_messages.py) checks these before the agent gets the message.
2. **A button catches taps.** Marketing templates should carry one labelled "Stop offers".
3. **The agent catches meaning.** When it senses a gentler refusal, it triggers the very same opt-out function.
4. **Staff catch the rest.** Put a button in their inbox and ask them to press it.

What happens after that:

- Send a single confirmation: "That's sorted. You won't get offers from us again. We'll still write about any order you place."
- Update permission before anyone builds another campaign list. Month end is too late.
- If they meant every kind of contact, tell your calling, SMS and email systems. If you cannot tell, act as though they did.

**Try this.** Begin a campaign, and opt out when it is half sent. A list fixed an hour before will still include that person. The cure is to check permission as each message leaves.

## The law sits on top

- **Health information.** WhatsApp's policy rules out sending or requesting it wherever regulations call for stronger safeguards. For a [clinic](https://hexpilotai.com/industries/medical-clinics), that should mean the time, the place and a link into its own portal.
- **India.** Calls and SMS fall under TRAI's rules on commercial communication. The general understanding is that WhatsApp falls outside them. Personal data is covered by data protection law in both cases. For the dates, see [our TRAI, DLT and DPDP Act guide](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp).
- **UK and EU.** Withdrawing consent must be as easy as giving it, under [Article 7 of the GDPR](https://gdpr-info.eu/art-7-gdpr/). Each country has marketing rules as well.

## That spreadsheet of old numbers

It is tempting to load the lot. Go through it source by source. Can you show the date each person agreed, what they agreed to, and the words they saw? Where you cannot, leave them off, and ask when they next message or buy. A few people who like hearing from you are worth more than a crowd who block you.

Continue to [approved messages and timing](03-approved-messages-and-timing.md).
