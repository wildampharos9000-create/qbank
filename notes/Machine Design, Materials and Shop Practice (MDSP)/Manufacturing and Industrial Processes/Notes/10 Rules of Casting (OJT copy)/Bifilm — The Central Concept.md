---
area: "Machine Design, Materials and Shop Practice (MDSP)"
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
type: note
board-subject: MD
---

# Bifilm — The Central Concept

> [!summary] The whole idea in one breath
> Reactive liquid metals (aluminium, magnesium, and the alloys that oxidise easily) instantly grow a thin, **solid skin** of oxide wherever the liquid touches air. Normally that skin floats harmlessly on top. But if the surface gets **folded over onto itself**, two skins meet back-to-back and get **buried in the metal** — and because their touching faces never bond, the result is effectively a **crack baked into the casting before it has even solidified**. Campbell named this folded-in double film a **bifilm** ("bi" = two). Rules 1 and 2 are, between them, the entire war on bifilms.

> [!info] Jargon decoder (used throughout the vault)
> - **Oxide** — a compound of a metal with oxygen (e.g. aluminium + oxygen → aluminium oxide, alumina). Hard, brittle, and solid at temperatures where the metal is still liquid.
> - **Oxidise** — to react with oxygen. Reactive metals oxidise almost instantly in air.
> - **Film / skin** — here, the microscopically thin layer of solid oxide on the melt surface.
> - **Entrain** — to drag something (the skin, air) from the surface *down into* the body of the liquid, where it gets trapped.
> - **Porosity / pore** — a gas-filled void inside the solidified metal (a tiny bubble frozen in place).
> - **Nucleus / nucleate** — the "seed" a bubble or crack grows from. Things rarely appear from nothing in a liquid; they usually need a pre-existing seed.
> - **Fatigue** — failure from many repeated loads (the way a paperclip snaps after enough bends), far below the load that would break it once.
> - **NDT (non-destructive testing)** — finding internal defects without cutting the part open (X-ray, dye penetrant, etc.).

> [!question] Theory check — read this first
> Almost everything in *this note* is **John Campbell's bifilm theory**: a powerful, widely-cited *framework* for explaining casting defects, but **not settled, universally-accepted textbook fact.** Parts are well-supported by experiment (that entrained oxide films exist and can initiate pores); other parts — especially the strong claim that bifilms are *the* central cause of nearly all porosity, cracking and property scatter — are **still debated**, most prominently against the older view that dissolved **hydrogen** drives porosity. There is also still **no single agreed test** that cleanly measures bifilm content. Throughout these notes, a **"Theory check"** box like this one flags where we're standing on Campbell's framework rather than on established physics. You were right to want that line drawn.

---

## 1. Why liquid metal has a skin at all
Some metals are extremely "hungry" for oxygen. Aluminium and magnesium are among the hungriest: expose a fresh liquid surface to air and an oxide layer forms in **milliseconds**. You can't stop it — even a tiny amount of oxygen will do, which is why (as we'll see in [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/1.2 Melting]]) it happens even under vacuum or "inert" gas.

Picture the skin on a mug of cooling cocoa, or the wrinkly film on warm paint. The metal's oxide skin is like that, except it is **solid, ceramic-hard, and forms instantly**. While the metal underneath is a mobile liquid, its coat is a stiff, dry shell.

> [!note] The crucial asymmetry: a "wet" side and a "dry" side
> The oxide film has two faces. The **inner** face (touching the liquid metal) is intimately wetted and **bonded** to the metal. The **outer** face (touching the air) is **dry** — chemically finished, with nothing to bond to. Remember this: *outer face = dry = won't stick to anything.* It is the whole reason a bifilm is dangerous.

## 2. How a bifilm is born (the fold)
Now imagine the surface gets disturbed violently enough to **fold over on itself** — a wave curling over, a splash slapping back down, a stream plunging into a pool. When the surface folds inward, the **dry outer faces of two pieces of skin are pressed together**.

> [!important] Why the fold becomes a permanent crack
> The two surfaces that meet are both **dry oxide** — and dry oxide doesn't bond to dry oxide. So you get two films lying against each other with **no join between them**, often with a sliver of **trapped air** in the middle. That unbonded interface is, mechanically, **exactly what a crack is**: two surfaces that aren't holding together. The metal solidifies around it, freezing the crack permanently inside the casting.
>
> Analogy: take two squares of cling-film, dust the outer sides with talc, and press those dusty sides together. They touch but won't stick — you've made a flat, sealed pocket that pulls apart with no effort. That talc-to-talc interface is the bifilm.

Contrast this with a **non-folding** disturbance: if the surface just stretches or rolls without ever turning the dry side inward (as in the gentle "rolling" of [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.3 Filling System Design/2.3.3 Horizontal Transfer Casting|tilt casting]]), no dry-to-dry contact happens, and **no bifilm forms**. That distinction — folding vs not folding — is the entire point of the critical-velocity rule in [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.1 Maximum Velocity Requirement]].

## 3. Why bifilms do so much damage
> [!question] Theory check
> The *existence* of entrained double films is well evidenced; the breadth of harm attributed to them below is largely Campbell's framework.

- **They act as cracks** → they lower **strength** and especially **fatigue** resistance (a part may survive one load but fail under repeated ones, because the bifilm is a ready-made starting point for a fatigue crack).
- **They make leak paths** → in pressure-tight parts (engine blocks, hydraulics, valve bodies), a network of bifilms lets fluid seep through; the part leaks even though it looks solid.
- **They are seeds for porosity** (see §4) → a thin bifilm can inflate into a rounded gas pore.
- **They hide from inspection** → although a bifilm can be *wide* in area, it is *incredibly thin*. X-ray radiography needs something thick enough to cast a shadow, and dye penetrant only finds cracks that break the surface — so bifilms routinely **pass NDT undetected** despite being serious.
- **They arrive at random** → folding is a chaotic, hit-or-miss event, so the *number* of bifilms varies from casting to casting, shift to shift. That randomness is exactly why turbulent processes give **scattered, unreliable** results — some parts fine, some bad, with no obvious change in settings.

## 4. The bifilm → porosity link (and why it's elegant)
Foundries have always blamed gas porosity on **dissolved hydrogen**: hot aluminium dissolves hydrogen, and as it freezes the metal can hold far less, so the excess wants to come out of solution as gas. But here's the catch from physics: a gas bubble **cannot easily appear in clean liquid from nothing** — forming a brand-new surface costs an enormous amount of energy (this is *nucleation*, and for a clean melt the barrier is effectively insurmountable). So the gas needs a **seed**.

> [!important] Campbell's proposal, step by step
> 1. A bifilm is a flat, folded crack with a trace of **air sealed inside** it.
> 2. That trapped air pocket is a **ready-made gas surface** — no nucleation barrier to overcome.
> 3. Dissolved hydrogen simply **diffuses into** that pocket and **inflates** it.
> 4. The bifilm unfurls from a thin crack into a **rounded pore** once it has puffed up bigger than its original length.
> So a "gas pore" is really **a bifilm that hydrogen has blown open.** The slogan: **no bifilm → no easy pore.** Hydrogen sets *how big* the pores get; bifilms set *whether there are any seeds at all.*

> [!question] Theory check — this is the live controversy
> This bifilm-first picture of porosity is the **central disputed claim**. Campbell and co-workers argue pores can't nucleate without bifilms and that hydrogen is only a contributor; the traditional camp treats **hydrogen content** as the primary control. As of the most recent literature it's framed as bifilms being "at least as important, if not more important" than hydrogen — i.e. a **strong, well-argued position that is gaining ground but is not yet consensus.** Treat the mechanism as a compelling model, not proven law.

## 5. How we make the invisible visible: the Reduced Pressure Test (RPT)
If bifilms hide from X-ray, how do we see them? By **cheating with pressure.** This simple, cheap foundry test is worth understanding because the notes refer to it constantly.

> [!example] What the RPT actually is, step by step
> 1. Take a small spoonful of the melt.
> 2. Let it **solidify inside a sealed chamber pumped down to about 1/10 of normal air pressure** (~76 mm of mercury, versus ~760 mm for a full atmosphere).
> 3. Any gas pocket inside the sample — air trapped in a bifilm's sandwich, or hydrogen coming out of solution — is now sitting under one-tenth the usual squeeze, so **it expands to roughly ten times its volume** (gas volume ∝ 1/pressure).
> 4. Defects that were far too small to see become big enough to show on an ordinary **X-ray radiograph** (or even when you cut and polish the sample).
>
> Because it lets gas inflate the seeds, the RPT reveals **two things at once**: (i) **how many** bifilms there are (how many spots appear), and (ii) **how much gas** is present (how far each spot has puffed from a thin crack toward a round pore). It's essentially a bifilm *and* gas detector in one.

> [!warning] The famous "no bubbles ≠ clean" trap (worth remembering)
> An operator degassed 200 kg of aluminium for just 5 minutes, ran an RPT, saw **no bubbles**, and declared the melt clean. After transferring it (two pours from a height) into a low-pressure furnace, a fresh RPT showed it **full of bubbles**. How did gas "reappear" in minutes?
> It didn't. The melt had been **high in hydrogen all along.** The short treatment hadn't removed the hydrogen — it had removed the **bifilm seeds**, so the gas had nothing to inflate and stayed invisible. The two transfer pours then **folded in fresh bifilms**, restoring the seeds, and the high hydrogen finally revealed itself. The lesson: **gas and bifilms are independent variables, and the RPT shows their product** — you can be fooled if you forget that. (More in [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/1.5 Melt Treatments/1.5.1 Degassing]].)

## 6. The two ways to fight bifilms (= the two Rules)
| Goal | When | Rule |
|---|---|---|
| Keep bifilms that already exist **out** of the metal you pour | melting, holding, transfer, treatment | [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/Rule 1 — Index\|Rule 1]] |
| Avoid **folding in new** bifilms while filling the mould | the few seconds of pouring | [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/Rule 2 — Index\|Rule 2]] |

Everything else in this vault hangs off those two jobs.

## See also
- [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.1 Maximum Velocity Requirement]] — the exact speed at which folding (and therefore bifilm creation) begins
- [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/1.1 Background]] — what a "good quality melt" means and the RPT evidence that real melts are far from it
- [[OJT/10 RULES OF CASTING/Home]]

#concept #bifilm #bifilm-theory
