---
layout: post
title: "הכר נא — מה תמר ידעה על אימות דו-שלבי"
description: "פרשת וישב, נסיך ניגרי ונר חנוכה בפתח: מה התורה מלמדת על נוכלים, אימות ובושה"
category: general
tags: [security, bible, 2fa, social-engineering, hanukkah]
status: outline
---

<!--
OUTLINE ONLY. Bullets are facts and notes for Fruch to write from, not prose for the post.
Per .claude/skills/blog-style-guide.md: the paragraphs are human-written; run
python3 _tools/voice_check.py on the draft before publishing.
-->

<div dir="rtl" markdown="1">

## Title options

1. **"הכר נא — מה תמר ידעה על אימות דו-שלבי"** (punny, the 2FA angle)
2. **"10 דברים שלמדתי על נוכלות מפרשת השבוע"** (listicle; the cue card is already the skeleton)
3. **"חותמך ופתילך ומטך: MFA, גרסת 1700 לפנה"ס"** (provocative, more technical)

## Structure

Story-driven technical post (pattern 3 in the style guide), like the Isaiah / Deus Ex post:
the shul talk → the two "הכר נא" → the tech parallels → Hanukkah → closing.
Alternative: number the sections 1-10 for the listicle title (mapping at the bottom).

[IMAGE: hero, see "Picture ideas" at the bottom]

## Hook: notes for the opening (yours to write)

- Open the same way the Isaiah post opened with Yigal: you gave the dvar Torah this Shabbat (Vayeshev, Shabbat Hanukkah), and this is the long version with the parts that didn't fit in the shul.
- The week: everyone was talking about "נוכלים", and the word is already in verse 18.
- Facts:
  - בראשית ל"ז, יח: "וַיִּתְנַכְּלוּ אֹתוֹ לַהֲמִיתוֹ". Same root as נוכל, and it is said about **brothers**, not strangers.
  - 2-3 Dec 2026: all six other MKs in Bennett's faction broke from him and kept negotiating with Eisenkot alone. "Conman" showed up in op-eds (Haaretz, Maariv) as rhetoric, with no criminal case. [LINK: ynet "אני נשאר"], [LINK: Times of Israel "Bennett dumped by his own faction"]
- Decision for you: how much politics goes into a tech blog. Option: one wink in the opening and the "burned deposit" at the end, and nothing in between.

## 1. הכר נא #1: real evidence, fake story

- Facts from the text:
  - ל"ז, לא–לג: the coat dipped in goat's blood. "הַכֶּר נָא, הַכְּתֹנֶת בִּנְךָ הִוא אִם לֹא". The brothers ask, and Jacob says "טרף טורף יוסף" himself.
  - The evidence is genuine (it really is Joseph's coat). Only the story is fabricated.
  - ל"ז, לה: "וַיְמָאֵן לְהִתְנַחֵם". Rashi: one isn't consoled over the living, since only the dead are decreed to be forgotten from the heart. Rashi on ל"ז, לד: 22 years.
- Tech parallel:
  - **Social engineering / pretexting**: the attacker supplies a real artifact (a real logo, a real colleague's name, a leaked real detail) and lets the victim fill in the conclusion.
  - Damage outlives the incident: leaked credentials keep getting reused and sold for years.
- [LINK: a source on credential reuse or breach-dwell numbers if you want a number; don't quote one without a source]
- Your angle to add: a phishing mail you saw at work or one your parents got?

## 2. הכר נא #2: Tamar asks for collateral

- Facts from the text:
  - ל"ח, יז–יח: Judah promises a kid goat "later", and Tamar asks for a pledge: "חֹתָמְךָ וּפְתִילֶךָ וּמַטֶּךָ".
  - Rashi / Onkelos: "עזקתך ושושיפך", the signet ring and the cloak, his most personal items.
  - ל"ח, כה: she doesn't name him. Rashi: "אם יודה מעצמו – יודה, ואם לאו – ישרפוני ואל אלבין פניו".
  - Sotah 10b: "נוח לו לאדם שיפיל עצמו לכבשן האש ואל ילבין פני חברו ברבים".
  - ל"ח, כו: "צָדְקָה מִמֶּנִּי".
- Tech parallel: **MFA factors**
  - Something you know / something you have / something you are (password / phone or key / fingerprint).
  - Signet ≈ hardware key (something you have, hard to forge). Staff ≈ ? Cloak ≈ ? (your call on the mapping; it's a joke, it doesn't need to be exact)
  - Facts worth checking and linking: NIST SP 800-63B treats SMS OTP as a "restricted" authenticator because of SIM-swap and interception. FIDO2/passkeys are phishing-resistant because the key is bound to the origin. [LINK: NIST SP 800-63B], [LINK: FIDO Alliance passkeys]
  - Tamar's evidence was used to let the other side confess, not to humiliate him. Possible link to **responsible disclosure** (give the vendor a chance to fix first).
- [CODE?] Optional: a tiny Python TOTP example with `pyotp` (`pyotp.TOTP(secret).now()`) to show what the "code to your phone" actually is. Only if you want a code block in the post.

## 3. The Nigerian prince now has your son's voice

- Facts:
  - The "Nigerian prince" (advance-fee / 419 scam) predates email: it goes back to letters and faxes, and the "Spanish Prisoner" con is 19th century. [LINK: Wikipedia "Advance-fee scam"]
  - Voice-cloning scams ("grandparent scam" with AI voice): the FTC issued a consumer alert in 2023. [LINK: FTC consumer alert on voice cloning]. Check before quoting how many seconds of audio a clone needs.
- In the shul version this is where 2FA comes in. In the post it can come before section 2 if the story flows better.

## 4. "פן נהיה לבוז": the shame is on the conman's side

- Facts:
  - ל"ח, כג: Judah can't find the woman and says "תִּקַּח לָהּ, פֶּן נִהְיֶה לָבוּז". Drop it, so we won't be laughed at.
  - Victims who don't report out of shame let the scammer move on to the next one.
- Tech parallel:
  - **Blameless postmortems** (Google SRE book, chapter "Postmortem Culture: Learning from Failure"). [LINK]
  - Orgs where clicking a phishing link gets you mocked get fewer reports, and reports are the early warning.
- Your angle: something from ScyllaDB / an earlier job? (only if you're comfortable sharing it)

## 5. Hanukkah: publish, and the sealed jar

- Facts:
  - Shabbat 21b: "נר חנוכה מצוה להניחה על פתח ביתו מבחוץ", and "לשנה אחרת קבעום ועשאום ימים טובים בהלל והודאה".
  - Same sugya: the one jar found "חתום בחותמו של כהן גדול".
  - Same sugya: Beit Shammai light 8 and go down, Beit Hillel light 1 and go up ("מעלין בקודש ואין מורידין").
  - הודאה, from the same root as יהודה. Judah confessed publicly (Sotah 10b: "יהודה שקידש שם שמים בפרהסיא"). Judah the Maccabee. "יהודים".
  - "הנרות הללו": "ואין לנו רשות להשתמש בהם אלא לראותם בלבד". A fire whose only job is to be seen.
- Tech parallels (pick one or two, not all):
  - **Sealed jar → signed packages**: PyPI Trusted Publishing and attestations (PEP 740), Sigstore. A Python-audience hook. [LINK: PEP 740], [LINK: docs.pypi.org trusted publishers]
  - **פרסומי ניסא → full disclosure / public CVEs / transparency logs** (Sigstore's Rekor is literally a public log you can't quietly edit).
  - **Beit Shammai vs. Beit Hillel**: the political wink (a faction that started at seven and went down to one).

## Closing: notes (yours to write)

- The shul ending: Tamar was almost burned ("הוציאוה ותשרף"). The voters' deposit, the mandates, "got burned" this week. Two kinds of fire: one that burns and one that lights, "לראותם בלבד". הכר נא.
- Optional: Gebirtig, "שריפה, אחים, שריפה", if you want it, and the tone around it.
- Sign-off in your style ("יאללה", "Fruch out", חנוכה שמח).

## Mapping for the listicle variant ("10 דברים")

1. The conman is familiar (ויתנכלו, brothers), → hook
2. Real evidence, fake story, → §1
3. He asks, he doesn't tell, → §1
4. The damage lasts (22 years), → §1
5. "I'll pay later"? Ask for collateral, → §2
6. Three identifiers = MFA, → §2
7. Evidence, not humiliation, → §2
8. Shame works for the conman, → §4
9. Confession stops the chain, → §2 / §5
10. Publish (נר בפתח), → §5

## Picture ideas (for the `picture` phase)

- Hero: a clay oil jar whose wax seal is a padlock or a fingerprint, in flat illustration style.
- Alternative: Tamar holding a signet ring, a cord and a staff laid out like three login factors on a phone screen.

## Pre-publish

- [ ] Every paragraph written by you
- [ ] `python3 _tools/voice_check.py _drafts/2026-12-04-hacer-na-fraud-vayeshev.md`
- [ ] All [LINK] placeholders replaced, reference-style at the bottom
- [ ] Rashi / Gemara quotes checked against a chumash (they were quoted from memory)

</div>
