# W: Austin's written customer messages (Lovable DB, quote_messages + order_messages)

## Stats

Sample: about 2,500 deduped customer-visible messages sent under Austin's user id, 2026-02-05 to 2026-10-18. Exclusions: automation not null; "Assisted by AI", "AI sidekick", "Quote End"; the mass "form a new relationship / what's holding things up" blasts; and, from 09-29 on, anything with em dashes, "Here's the", "Reply here or text me" blocks or HTML layouts. I read about 330 of the messages in full. The numbers come from SQL over the whole deduped set with HTML, quoted reply chains, URLs and the pasted "If you are ready to rock n roll..." block stripped.

| | Feb-Jun (n=1,236) | Jul-Sep 28 (n=1,098) | Sep 29+ (n=163) |
|---|---|---|---|
| Median words | 30 | 33 | 99 |
| Mean / p90 words | 42 / 91 | 49 / 103 | 148 / 331 |
| Has a "?" | 42% | 32% | 44% |
| Contains "..." | 54% | 51% | 2% |
| Contains spaced " ... " | 44% | 36% | 1% |
| Contains ":)" | 14% | 16% | 1% |
| Opens with Hi/Hey/Howdy/Hello | 57% | 62% | 74% |
| Opens "Hi [Name] ..." or "Hi [Name]," | 50% | 59% | 69% |
| No greeting | about 40% | about 38% | about 26% |
| Signed "-Austin" or "Cheers, -Austin" | 7% | 4% | 6% |
| Contains the pasted "rock n roll" block | 3% | 16% | 28% |
| Contains "I" / "we, our, us" | 50% / 47% | 51% / 51% | 64% / 78% |
| ALL-CAPS emphasis word | 6% | 10% | 13% |
| "let me know" | 11% | 9% | 10% |
| Pushes a call or the /book link | 10% | 6% | 10% |

- **Length:** the typed era (before 09-29) is short, a median of about 30 words, with a long tail of 100+ word "how I'd build it" explanations. Roughly a third are one-liners under 15 words.
- **Sign-off:** he rarely signs. Where "Cheers, -Austin" appears it is usually the pasted quote block, or a long first-quote message.
- **Greeting:** "Hi [Name]" is the default. The 40% with no greeting are mid-thread replies: "Did you receive the invoice for the 2 sets?", "Please send over your files and I can get a designer working on building your proofs right away :)".
- **Pasted block (typed era):** "If you are ready to rock n roll, the quote is already active and ready for you to choose an option, a qty, and continue on to checkout. From there we will kickoff a designer on building/optimizing your print-ready files and digital PDF proof. If you have questions... book a one-on-one consultation with me... Cheers, Austin (founder /peppermint)". It is boilerplate, not spontaneous voice. From 09-29 the A/B/C "reply / text me / book a call" menu appears; it is agent or template output.
- **Rough situation mix (typed era, keyword-classified):** first quote or offer about 230; revised quote about 150; price, budget or discount about 165; follow-up nudge about 90; shipping, turnaround or delay about 120; apology about 55; files or art about 125; call push about 200; upsell or downsell about 20; close-out about 20; proof-related is inflated by the template; other short replies about 800.
- **Common openers (typed era):** "Hi [N], Here is an offer / the quote / a preliminary..." (about 190 combined), "Hi [N], Nice chatting with you" (47), "Hi [N], Thank you for your patience / Thanks for..." (about 45), "Hi [N], Austin here, founder of Peppermint" (7+), "Hi [N] ... [thought]" (the ellipsis as a pause after the name).
- **Data caveats:**
  - Almost every row is `portal`, `web` or `migrated` source. `source='email'` rows are almost all automated follow-up blasts, so there is almost no emailed-reply voice here.
  - Austin's own internal notes in the last 60 days are essentially absent. What exists is agent output (POSTURE, ART READ, "Current print file set to vN", thread holds). I could not sample his informal register with the team from this source; use WhatsApp or calls for that.
  - Treat everything after 09-29 as dictated or AI-polished (see NEW below).

## Verbatim Austin lines (anonymised, lightly trimmed)

Typed era (Feb to Sep 28), unless marked (D) for dictated-style, Sep 29 and later.

**[opener]**
- "Hi [Name], Austin here, founder of Peppermint :) Can we please have a short call tomorrow to confirm things for your project... it will be more efficient over the phone to knock things out."
- "Howdy [Name], I think offwhite textured cotton is perfect for this."
- "Hi [Name] ... I was wondering when I would hear from you!"
- "Hi [Name], Cool site :) I like the plastic looking 3D buttons, groovy."
- "Hi [Name], Would love to work with your group, sick work on the site :)"
- "Hi [Name]... nice to find you in my inbox :)"
- "Hola [Name], Here is an offer for your project. This price is all-inclusive."
- "Hi [Name], Looks like an interesting project and a great fit for Peppermint."

**[qualifying]**
- "Are we quoting 1 set of cards, or cards for the whole team? If team, how many names?"
- "Are you looking for good, better, or best here?"
- "Are we shipping to the US or elsewhere?"
- "Do you have a design you can send over? Do you mean black paper? Or dark green paper or? Shall we jump on the phone tomorrow maybe?"
- "What is your max budget for this project?"
- "It helps to know if we're talking $250 or $500 etc."
- "Be honest with me... how much are we over your expected budget here?"
- "Curious to know why those didn't work out. Were they over budget? Are you guys just super busy, or is the design not final...? Let me know whatever is needed. We're flexible."

**[teaching/physics]**
- "You will get a better emboss by using softer, more malleable material like uncoated cover stock."
- "We can't do raised spot UV ON TOP of foil just FYI... nobody can."
- "Duplex just refers to merging 2 layers of 16pt paper together to create a double thick 32pt paper."
- "The NFC chip can't scan through the metal. That's why we do this hybrid construction with plastic on the back."
- "Obviously you can't compare ink to foil, they are different animals."
- "All this detail, gradients, shading, photographic stuff CANNOT be reproduced faithfully in hot foil stamping. I would advise against it for a more elevated look."
- "Soft touch is a hard, dense material so the deboss will be rather subtle."
- "With hot foil we have control over the color... the raised foil has a bubbly kind of 3D look, not quite as crisp on small letters."
- "It takes us the same amount of effort to print 1 piece as it would an entire set."

**[recommendation]**
- "Here is how I would produce your card for highest end look... I would take a true black uncoated stock, stamp on it in gold and non-metallic white, then glue it to a layer of ivory cotton."
- "I would highly recommend the cotton + deboss variation... the result is super high end and sophisticated."
- "I dropped the duplicate logo as it was hurting my soul."
- "This is obviously an AI render but a good start. It will need a lot of help to translate well to foil stamping."
- "Historically shields for royals always carry symbols not text, so that was my inspo."
- (D) "That will be the most high-end, sophisticated look. If you guys are selling high-end 911s... this is the understated sophistication that I think is a good call for you."
- (D) "I think it would be cool to take our specialty holographic paper, add a holographic foil stamp on top of it, then glue that to a black paper that's truly pre-dyed black. I think that'd be a really cool card."

**[price/budget]**
- "I have added a 10% first time order discount to nudge you over the edge."
- "What if I offer 15% off, does that get us under budget? Or what is your max budget, perhaps I can quote alternative production specs?"
- "For the specs you are after, a more realistic budget would be $300 per set."
- "Our price is all-inclusive: design rebuild, back and forth proofing till you're happy, and ground shipping."
- "If you order all items on 1 invoice I can offer 10% off."
- "If we come in way over others, let me see their specs so we can make sure it's apples to apples and meet or beat."
- (D) "I shouldn't even be given the 10% off, to be honest. All this die-cut stuff... premium European-imported paper, it's a very fair deal, and [designer] worked really hard on the design."

**[saying no]**
- "We don't do rush orders. We're just not really set up for that, and our press calendar is always perpetually booked."
- "It's a groovy project, but we don't have time to help you work on this at the moment. I'm sorry."
- "We unfortunately don't have capacity in our production calendar this month any longer for this project so we're gonna have to pass for now."
- "I can tell you pretty confidently though, we are not going to make your deadline."
- "I'm happy to still put a quote together, but I just want to be realistic."
- (D) "There's absolutely no way true embossing can turn around that fast, and we don't like to do rush orders, to be honest." Then a fast alternative: "Raised Spot UV on our 20-point soft-touch... ships in 2 to 3 days."

**[AI render]**
- "I did some more renders of my own since I didn't like what the app made."
- "That top layer part is a bit of a hallucination by AI of what is possible... we would need to simplify things a bit but I believe we can capture the spirit of this."
- "These are production simulation renders. The AI is not 100% one-to-one, but it is pretty dang close."
- "Please keep in mind we have to rebuild by hand any designs coming out of chat gpt to create layered vector files."
- (D) "Although the thermography here is a little bit inaccurate, it won't be completely uniform like this."

**[delay/mistake/recovery]**
- "Terribly sorry for the delay... I was gone 2 weeks in Mexico and we are slammed so trying hard to get caught up."
- "My apologies, I was out sick a couple days."
- "My estimator was off on that first one, here is a better offer."
- "I've slept a few times since we last talked." (dry humour, in a slow thread)
- "Sorry, we changed it up on the versions line there but forgot to change the number total."
- "Yes, we have received payment, sorry the programmers are doing some changes today and things went wonky for a bit."
- (D) "Hey [Name], sorry, the AI went a little bit wonky there. Can we have a call on Monday?"
- (D) "Sorry, we found the vector files you sent on the 23rd, and they look great, so we're going to use them. Your proof is up next."
- "Some variance/tolerance is expected on foil application. Is it on 100% of the cards? Are they still usable? Shall I give a partial refund or do they need to be reprinted?"
- "We will comp the shipping and get these to you as a show of good faith. I hope you will give us a shot on the premium version when you don't have a time crunch."

**[rush]**
- "We will tag it with priority and upgrade the ship service to express on the house of course."
- "Free ground shipping is in your quote but we can upgrade to 2 day air or next day air. This does not mean the production time will be rushed."
- "Deadline is doable but tight so let's please confirm this on Monday."

**[closing/next step, payment-first]**
- "Please choose a quantity and check out. We can get this started for you."
- "We always collect art files after payment."
- "You mentioned a couple times now you would get payment arranged. I would def suggest paying something at least so my team knows this is a real live serious order."
- "Our design team is all booked out so we can only spare resources for live confirmed orders."
- "Quote is valid for 30 days, but when you pay it's cool to block/schedule the press time."
- "Shall we invoice and get started?"
- "Am I good to start a designer on some or ALL of this? Or you are ready to pull the trigger on the other stuff?"
- "Nice move [Name]!! We won't let you down :)"

**[call push]**
- "I require a phone call with you first to confirm everything before I can get hard/intelligent numbers."
- "There are a few ways this card can be produced that are more efficient to discuss over the phone."
- (D) "Would you mind booking a call with me for Monday, just to go over things on the phone? I think it will be a little smoother."

**[follow-up/nudge]**
- "Hi [Name] ... any questions on the quotes I sent over?"
- "Still interested in this project? Out of budget?"
- "Why did this quote get closed? I have a good idea how to build this, or was the price too high in our preliminary quote?" (D)
- "I just do some bulk check-ins with my open projects now and again to make sure nobody needs me... take as much time as you need."

**[close-out/rapport]**
- "Roger that [Name], we're here whenever you're ready."
- "Okie dokie [Name] ... we're here whenever you're ready."
- "Rock n Roll sir ... see you then :)"
- "Cool Cool, if I don't see your email because I'm away from my desk, feel free to text me."
- "Yeah sure dude, if your AI is worried about the $5 you can keep it :)"
- (D) "Cool, man. Nice chatting with you. I'm here off and on today, so if you got any questions or you're ready to send art, just let me know. I'll check back in with you in between family stuff today."
- "If it's groovy, then you pay the rest and we run the others. If it's not, then fine..."

## Patterns

- **Consult order, when written:** warm greeting with name, then a reaction to the idea ("Cool project :)"). Next a qualifying batch of 2-4 short questions: 1 set or team, ship where, design or vector in hand, budget. Then "here's how I'd build it" in plain material language (paper, thickness, foil, deboss), with an honest limit if there is one. Then what's included (all-inclusive, design rebuild, proofing, ground shipping) and the link, then the checkout or call nudge.
- **Rhythm:** short, chatty, spoken. Questions are stacked in one message. The thought-pause "..." carries a lot of the cadence, either after the greeting ("Hi [Name] ... ") or between clauses. Mid-thread replies are one or two lines.
- **Humour:** dry and self-aware ("I've slept a few times since we last talked", "hurting my soul", "hallucination by AI", "things went wonky", "sick work on the site"). Praise is casual: "Cool project / groovy / sick".
- **"I" vs "we":**
  - "I" for judgement, design opinion, personal promises and quote edits: I would build it, I have added 10%, I'm happy to get on a call.
  - "We" or "our" for production, price inclusions, policy and capacity: we typically need 15 business days, we reprint, our press calendar.
  - Team members appear as helpers, not gatekeepers: "my pressman", "my estimator", "my sample gals", "my colleague", "[designer]'s concept", "I kicked her off today", "I'll bring a designer in".
  - He does name the team ("Francis's pricing", "Bailey and I recommend...") and says "I will get a designer on it", so the one-voice rule fits "founder who delegates to a visible team".
- **Honesty moves:** states constraints early ("nobody can", "not even close", "I don't think any of these can make it"), then offers an alternative that works. Negatives are followed by "we'd love to quote your non-urgent projects".
- **Emphasis:** CAPS on one word for the key fact (ONLY, WAY, DEBOSS, NO COLOR, ALL), roughly 10% of messages.
- **Signature phrases, rough counts in the deduped set (typed era):** "we can" 440; "I think" 108; "cool" 115; "budget" 108; "right?" tag question 92; "sorry" 86; "happy to" 74; "love to" 54; "comp(ing)" 61; "super" 38; "def" 36; "kickoff/kick off" 45; "roger that" 29; "jump on the phone" 31; "vibe" 27; "my pressman" 19; "groovy" 18; "hash it out" 14; "all-inclusive" 13; "okie dokie" 5; "rock n roll" 6 (plus the pasted block).

## NEW vs v2 (and contradictions)

1. **The voice split at 09-29.** Typed-era messages are ellipsis-and-smiley (about 50% have "...", about 15% ":)"). Later messages that look like his (dictated via voice or AI-cleaned) have almost none (2% and 1%). Instead they use full sentences, contractions (I'll/we'll about 25% vs about 0.3% before), "okay?", "right?", "man", "Cool, man", "to be honest" (0% before, 3% after). If the v3 skill is meant to sound like current Austin, the " ... " and ":)" rules from v2 should be softened for long messages and kept for short, typed-feeling replies. **Contradiction with v2** if v2 treats them as universal.
2. **Greeting set is wider than "Hi":** Howdy, Hola, Aloha, Okie dokie, "Hi [Name] ... ", "Cool Cool", "Yep", "Sure sure", "Rock n Roll sir", "Nice move!!", "Roger all that".
3. **Self-intro:** "Austin here, founder of Peppermint :)" on first touch or when he steps in on a thread started by someone else.
4. **Qualifier trio:** "1 set or whole team?", "shipping to US or elsewhere?" and "good, better, or best?" Also "Be honest with me... how much are we over your budget?" and "Is that a realistic budget?".
5. **Payment-first, calendar-booked stance:** "we can only spare resources for live confirmed orders", "block the press time", "pay something so my team knows this is real". This is firm, not apologetic.
6. **Honest-limit lines:** "nobody can", "hallucination by AI", "not even close". He admits the AI render's limits before the customer finds them.
7. **Soft self-deprecating recovery:** "my estimator was off", "things went wonky", "the AI went a little bit wonky", "I've slept a few times since we last talked".
8. **Jargon he uses unprompted:** ALTERNATIVES mode vs BUNDLE mode (to a customer, about quote setup), "per set", "comp the design", "spec", "live order", "block the press time", "in-hands date".
9. **Rapport with a taste angle:** compliments the customer's site or brand ("sick work", "cool site", "love Sound Toys... use their plugins on a ton of my mixes"), plus short personal references (family stuff today, my dad had a 911).
10. **Small-room, human closes:** "We're here whenever you're ready", "Nice chatting with you" (47 openers), "Talk to you Monday".
11. **Absent from the lists of v2:** "sick", "wild one", "dude/man" (rare, only with casual customers), "yall/guys/ladies", "nudge you over the edge", "hurting my soul", "tolerance/variance is expected".

## Words and phrases he never uses (or that sound fake)

- Corporate or stiff: "Dear", "Kindly", "Regards", "Best regards", "Please find attached", "I hope this finds you well", "circle back", "leverage", "synergy", "delighted", "thrilled", "amazing", "exciting".
- Em dashes. He uses "..." and commas; the em-dash-heavy, colon-lead-in ("Here's the build:") long messages are agent voice.
- Emoji beyond ":)". No hearts, rockets, check marks.
- Apologising for the price. He defends value and offers a cheaper spec instead.
- Naming the vendor, factory or location to customers.
- Promising rush or false speed. His honest "no" is part of the brand.
- A long bulleted menu of options with bold headings; his options are a sentence or two each ("I quoted double thick and triple thick").
- Founder-only phrasing for operations ("I'll personally handle everything"): he delegates visibly to designers and the team.

*Source tables only, read-only. No internal-team register sampled (see caveats). Customer names, contacts and vendor names removed.*
