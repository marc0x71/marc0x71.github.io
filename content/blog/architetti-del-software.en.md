+++
title = "Software Architects. But for Whom?"
date = 2026-12-24
description = "If software becomes easy to produce, who do we sell it to? Freelancers with armies of agents, clients who do it themselves, and seniors nobody is training anymore."

[taxonomies]
tags = ["ia", "coding"]
+++

Writing software gets easier every day. The news is usually met with enthusiasm: you produce more, in less time, for less money. But I keep asking myself one question: if software becomes easy to produce, who do we sell it to?

Let me try to put my thoughts in order, starting from what I already see today.

## One prompt and the website is ready

Asking an AI to write you a website is child's play by now. You write a prompt and there it is, ready to publish.

You might then wonder who will ever look at that website, given that social media rules the roost and that, when you need something, you just ask an AI. But maybe that's another problem.

The point is that a job people used to commission and pay for until yesterday can now be done with a request typed into a chat. And I don't think it will stop at websites.

## Freelancers on "steroids"

Tomorrow, and maybe as early as 2027, many of the models we're used to might not work anymore.

Take a very common one: company X wins the contract and covers the software production thanks to an army of freelancers behind it. Until now it made sense, because a project of a certain size took a lot of people and someone to coordinate them.

Now imagine that one of those freelancers has an army of agents at their disposal. They could offer the same kind of service on their own, maybe at a third or a quarter of the cost. At that point company X finds itself competing with the very people who were working for it the day before, and for a small or medium-sized IT company, keeping up with those prices can become unsustainable.

Sure, company X can use agents too, and it can also guarantee a continuity that a single person struggles to offer. But to stay in the market it will have to lower its prices, and it won't need all those freelancers anymore either.

For the client, everything changes. Where they used to choose among 10 companies in the industry, tomorrow they might choose among 100 suppliers, and many of them wouldn't even be companies: they'd be individual freelancers on "steroids".

Read this way, it would seem like good news at least for them: the market gets more competitive, prices drop, companies suffer, and freelancers go from collaborators to suppliers. But that reading stops too soon.

## The client becomes the supplier

Let's be honest. Today, if you need a company website, if you have to integrate with a particular service, if you need to do anything at all, who do you turn to first?

You open your AI chat and ask. Or better yet, you have the AI do it for you.

This is the step that worries me most. As long as it's only the number of competitors that grows, the market gets tougher, but it's still a market: someone has a need and someone sells. If instead the client produces what they need on their own, a large part of those sales simply never happens. The 100 suppliers end up fighting over the little work that's left.

The client brings development in-house and becomes their own supplier. Maybe they hire 2 or 3 people to look after it. Maybe. Or they get just one "doped" freelancer, perhaps two, and that's all they need.

I already know what the objection will be. A company website is not a program that handles payroll or health data: that takes maintenance, security, and someone who answers for the mistakes. And if software costs less, maybe people who couldn't afford it until now will start asking for it too. True, the work won't disappear entirely. But if one person can do what used to take ten, demand would have to grow tenfold just to get back to where we started.

Large companies deserve a separate note. For them, having an outside firm that is contractually and legally accountable for any disruption will probably outweigh the desire to bring everything in-house. So software houses won't disappear, but many could shrink and turn into something else: a shell offering legal guarantees, continuity, and risk management, resting on a tiny core of 2 or 3 highly productive seniors or freelancers with their AI agents. The client keeps paying a company, but behind that company there's no army anymore.

So what about that whole army of freelancers we had before?

## "You need to become architects"

For them the answer is ready, and it comes from the "visionaries": you're not developers anymore, you need to change your approach, you need to become software architects.

The reasoning itself holds up: if agents write the code, people are left with deciding what to build, how to organize it, and how to verify that it works. And maybe that also leaves more freedom to create new things.

Except that they also tell us that, by now, there's no point in reviewing the code. I disagree, and I've already written about it in [AI in Programming: Tool or Crutch?](https://blog.marcobollero.it/en/blog/ai-strumento-o-stampella/): generated code must be read, understood, and verified, always. But to judge it, you need to know what to look for.

## You don't become an architect overnight

Being an architect takes more than knowing how to code. You need to know the patterns, both in code and in architecture, and above all you need to know when to apply them. And you don't learn that unless you sweat blood over it, unless you "live" those patterns.

Some will say that AI takes care of the patterns. I doubt it. AI tries to solve the problem in front of it, not the one you'll have after 100 iterations.

Here's an example. You ask an AI to send a confirmation email for every order, and it adds the sending inside the function that records the order. It works. Then you ask for a text message too, then an alert to the warehouse, then a notification to the courier. It works every time, and every time that function gets longer. Someone who has been through it before would recognize, at some point, that the problem is no longer adding yet another notification, but separating the recording of the order from everything that follows from it, for example by introducing an Observer. Experience also helps you understand when the time has come to change your approach, to go back and rework what you did at the start.

Prompt after prompt, the AI is unlikely to stop and rewrite everything using the right pattern, unless you explicitly ask it to. If you're not the one who defines it up front, or who recognizes the moment when it's needed, the AI is unlikely to do it for you.

I'm not claiming that AI is incapable of designing a good architecture: with the right guidance, it can. I'm claiming that delegating the production of code doesn't automatically mean acquiring the skills needed to govern its development.

## Who will train the next ones?

Maybe you can study patterns in books, but usually you learn them in the field, or thanks to a senior who points you in the right direction from the start.

The thing is, many of the seniors I know will be retiring soon. And who will take their place? If agents write the code and companies can get by with 2 or 3 people who are already experienced, or with a single "doped" freelancer, it could become less and less worthwhile to hire a junior and give them time to make mistakes. And yet that's exactly how you become a senior.

So they're asking all of us to become architects just as the path to becoming one risks disappearing.

## Architects, but for whom?

Then there's the problem I started from. The advice to "become architects" only talks about how our work is changing, and takes for granted that there's still someone on the other side willing to buy it. It explains how to produce software differently, without telling us who will ask us for it.

For the few who already have the necessary experience, there will probably still be work. But what about everyone else?

So fine, let's be architects. But architects for whom, if everyone now makes their own software? And ten years from now, when that software needs to be put back on its feet, who will still be able to do it?
