---
date: 2026-11-30 20:44:00
draft: true
featured: false
title: "D6 Solo System: Core Rules"
summary: A small, genre-agnostic solo roleplaying game built around pools of six-sided dice and one roll per combat exchange.
slug: d6-solo-system-core-rules
tags:
  - rule-hacks
  - combat
categories:
  - Rules and Tools
---
{{< download file="solo-rpg-core-rules-0.1.pdf" label="Core rules" details="PDF · v0.1" >}}
I wanted a solo roleplaying game I could use in different settings without having to learn a new set of rules. In this first playtest version (v0.1), the player makes all the rolls. A sword, a stun baton and a spell can use the same rule when they do the same thing in the story.
{{< /download >}}

Use these rules when your character tries something risky. When you need to find out something about the world, use the [solo oracle and event tables]({{< relref "/posts/rules-and-hacks/d6-solo-system-oracle-and-event-tables" >}}). “Does the wolf try to drag me away?” is an oracle question. “Can I wrench free?” is an action roll.

## Make a character

{{< download file="solo-rpg-character-sheet.pdf" label="Character sheet" details="PDF" >}}
- **Attributes:** Assign 4, 3, 3 and 2 to **Body, Agility, Wits** and **Presence** in any order.
- **Skills:** Put one at rank 3, two at rank 2 and three at rank 1. The rest start at 0. The skills are **Fight, Shoot, Move, Sneak, Notice, Influence, Know, Fix** and **Survive**. Pair a skill with the attribute that fits your approach.
- **Advancement:** Earn 1 experience point per session and 1 per major objective. Buying the next skill rank costs twice that rank, up to rank 5.
{{< /download >}}

### Personality

Describe your character with opposing traits such as **Cautious / Fearless** or **Trusting / Suspicious**. Each pair starts at 3; adjust it freely between 1 and 5 at character creation. When you're unsure how your character would react, roll one six-sided die (d6). If you roll at or below the score, favour the left-hand trait; otherwise, favour the right. If you already know what they'd do, go with that.

Whether you rolled or chose, acting on a trait marks a half-step towards it. A second act in the same direction clears the mark and moves the score by one (up for the left, down for the right). An opposite act cancels the mark. Roll against the whole number until the score changes. At 1 or 5, acts that would push the score beyond the range leave no mark.

## Roll for an action

Roll when the outcome is uncertain and failure matters. Say what you want and what happens if you fail.

1. Start with **current attribute + skill rank** in dice.
2. Add one die per clear advantage and remove one per clear disadvantage. Subtract the foe's **Menace** (or the replacement value from an applicable tag) and one die per **Wound**. Roll at least **1d6**.
3. **No sixes:** the stated consequence happens. **One six:** you succeed. **Each extra six:** take a fitting benefit, such as acting quietly or creating an opening.

You can **push** a failed roll once by rerolling the pool. Name and pay a concrete price first, such as spending your last charge or leaving evidence behind.

## Fight in exchanges

An exchange is a beat in the fight, however long that takes in the story. Say what the foe is about to do, then choose how you respond: counterattack, evade or change the situation. The response determines your attribute and skill; Menace applies whichever you choose.

One action roll resolves the exchange. On a success, your response works and averts the immediate threat. If you attacked, deal your weapon's damage; each extra six adds one damage or buys a manoeuvre such as driving the foe back. On a failure, the foe follows through. Roll straight against an established threat; ask the oracle only if you're unsure what the foe does.

### Opponents and gear

Give each foe **Menace** (its dice penalty and default damage), **Vigour** (the damage it can take) and a **tactic** (what it does). The tactic can override its damage or make it mental instead of physical. Tags replace Menace for a specific approach: a skeleton with Menace 2 and Vigour 1 might have Menace 4 against turning undead. That tag changes the penalty, but its default damage stays at 2. Opponents are finished when it makes sense in the story.

Light, standard and heavy weapons deal **1, 2 and 3 damage** respectively. Gear and spells can grant bonus dice when they help; action-pool modifiers never change a foe's damage.

Once you know the incoming damage, you can choose whether to roll armour for that hit. Light armour starts at **2d6** and heavy armour at **4d6**. Each six cancels one damage; each one lowers the armour's rating by one. At zero it's useless until an armourer restores it. A fully cancelled hit costs no Body or Wits and causes no Wound.

### Damage and recovery

Physical damage lowers current **Body**; mental damage lowers current **Wits**. Use the reduced values in later pools. At zero in either, you're **Broken**: out of the fight, though you can still act with **1d6**. Each damaging hit while Broken adds a **Wound**. At three Wounds you're dying and can't act; further damage kills you.

Recover one point of Body and one of Wits per scene, including a genuine breather. A safe night's rest restores both to full, and each full day of safe recovery clears one Wound.

I'm still testing how armour wears out, how to handle several foes in one exchange, how wide the Menace range needs to be, and when mental damage and armour should interact.
