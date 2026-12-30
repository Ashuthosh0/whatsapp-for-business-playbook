# 5. The monthly bill

Three parties take a share: Meta, by the message; your provider, through its plan and markup; and your own staff, in hours. Quotes often roll the first two into one figure. We checked all of this chapter in December 2026.

## Meta's share

Charging has been [by delivered message](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) since July 2025. Two things set the rate: the category, and the country of the number you are writing to. Your own country does not matter.

**You pay for:**

- marketing templates
- authentication templates
- utility templates, and since 1 October 2026 that includes those sent inside the 24-hour window
- free-form service replies, once a business number has used its 1,000 free ones for the month

**You do not pay for:**

- anything a customer sends you
- any of the above while a free entry point window is open

The small print that shifts a budget:

- Unused free replies expire at month end, and one number cannot borrow from another.
- Free entry point windows start when a person comes in from a Click to WhatsApp ad and you answer in time. They run for up to seven days.
- Volume tiers exist for authentication and utility, but not for marketing.
- With no payment method on file, Meta stops delivering service messages once the free ones are gone. You would think the system had failed, so look into it today.
- New rates can start on the first of January, April, July and October. Add all four to your calendar.
- Meta's Business Agent has separate rules and is charged by the token.

A note for India. Eligible businesses had until 31 December 2026 to switch their accounts to billing in rupees. From January 2027, Meta says, it will not deliver from the accounts they hold in other currencies. Rupee rates for messages to India are unchanged in its notice for 1 January 2027.

## Forecast a month

Let the [bill estimator](../examples/bill_estimator.py) do the arithmetic. With no file it prints an example. To price your own month, describe it like this:

```json
{
  "currency": "INR",
  "marketing": 9000,
  "utility": 6000,
  "authentication": 500,
  "service": [3200, 700],
  "provider_markup": {"marketing": 0.10, "utility": 0.03}
}
```

```bash
python examples/bill_estimator.py month.json
```

Give `service` one figure for each business number, since each has a free allowance of its own. The built-in rates come from [press reports on India](https://www.freepressjournal.in/tech/how-much-does-india-have-to-pay-for-whatsapp-messages-from-october-1): marketing at 0.8631 rupees and everything else at 0.115, tax not included. Swap in the figures from Meta's current rate card.

### An example in full (hypothetical)

Picture a furniture shop that runs two numbers. In a month it sends 9,000 marketing messages, 6,000 utility messages and 500 passcodes. It writes 3,200 service replies from the first number and 700 from the second.

| Charge | Working | In rupees |
|---|---|---|
| Marketing messages | 9,000 x 0.8631 | 7,767.90 |
| Utility messages | 6,000 x 0.115 | 690.00 |
| Passcodes | 500 x 0.115 | 57.50 |
| Service replies | (3,200 - 1,000) x 0.115 | 253.00 |
| Before tax | | 8,768.40 |
| 18% GST | | 1,578.31 |
| **Owed to Meta** | | **10,346.71** |

Number two leaves 300 free replies unused, and they are gone. Of the amount before tax, 89% is marketing. Do not spend time debating anything else.

## Your provider's share

You need four facts: what the plan costs, how often you pay it, what each additional user costs, and the markup for every category. Work out the whole bill at the volume you expect. Plan prices alone mislead.

**Hypothetical comparison**, on top of what Meta charges:

| Marketing messages a month | Provider A: plan 1,000, markup 0.20 | Provider B: plan 4,000, markup 0.05 |
|---|---|---|
| 30,000 | 1,000 + 6,000 = 7,000 | 4,000 + 1,500 = 5,500 |
| 5,000 | 2,000 | 4,250 |

So B wins at the higher volume and A at the lower. For genuine published prices, see [four Indian BSPs compared on plans and rates](https://hexpilotai.com/blog/whatsapp-business-api-pricing-india).

## The share that quotes leave out

- **The language model.** Multiply monthly replies by average tokens, then by the price of your model.
- **Reading chats.** We assume two to four hours a month.
- **Inbox seats.** Count those who reply, and leave out those who would just like to look.
- **Getting started.** Allow for testing, integrations, templates, verification and the number.

Has the integration work grown? Untidy order or product data is a common reason. In that case, do a small [workflow project](https://hexpilotai.com/solutions/workflow-automation) before the chat one. You can spot this sooner with [an audit that ranks what to automate](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit).

## Trimming it

1. **Narrow your marketing.** Choose people who bought or read something in the past 90 days. Dropping from 9,000 to 5,000 in the example keeps 3,452 rupees in your pocket, before tax.
2. **Guard your utility templates.** If one turns into marketing, it costs more than seven times as much at the India rates above.
3. **Reply once.** Breaking an answer into four bubbles did no harm while every service reply was free. After the first 1,000, you pay for each.
4. **Cut the filler.** People like to know about "dispatched" and "out for delivery". Hardly anyone cares about "label printed".
5. **Clear out dead numbers.** A failed send costs nothing, but it buries genuine faults in your reports.

## Does it pay?

Counting messages will not tell you. Divide what you spend by what you achieve:

```
spend = Meta + provider + model + review hours
cost of one result = spend / (orders, bookings or cases closed)
```

Do this sum for your present way of working, staff hours included, before you launch. Skip it and no one can prove a difference afterwards. To follow it over time, a basic [live dashboard](https://hexpilotai.com/solutions/live-analytics-dashboard) will do.

Continue to [receiving and launching](06-receiving-and-launching.md).
