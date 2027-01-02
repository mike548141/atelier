- [~] (claimed 2027-01-02-1752, session 94708ddd, wt: atelier-qr-9470-doctrine) **When the direction is clear, build and test first and review after; wait for
      a design review only when it is not, or when the work ahead is very large**
      `[S][doctrine]`. A hand-up from a private child: the principal's typed words to
      a session there, 2026-12-28 (afternoon, NZDT), verbatim except the two square
      brackets, which stand in for a system's name and its fault:

      > It is valuable to get a fable review of a design before building when we dont
      > know what direction we should take, the review considers what options have been
      > considered or missed, the trade off's with each option, and challenges the
      > thinking.
      > But many times I think you have a clear direction of travel and should continue
      > on to building before a review is undertaken. The recent work on [a login
      > service] in a session that found [a security fault in its configuration] is an
      > example of that. In these situations I think atelier doctrine should direct
      > claude sessions to not wait for a fable review but carry on to build and test
      > the work because the direction is certain i.e. create a more secure
      > configuration that addresses the security defect […].
      > To be clear there still needs to be a fable review to ensure the security
      > defect in this case is throughly and properly fixed, and it has not created
      > other issues or risks which could be security related or others like
      > availability, maintenance, performance etc...
      > In the cases where the direction, or way forward, is clear then building and
      > testing it only increases the information that we give the reviewer to check.
      > For example in testing we might find that certain configurations simply do not
      > work or perform poorly, or create new risks or issues.
      >
      > The other factor that may trigger us to do a review first might be the sheer
      > volume of work, change, risks, or issues we have ahead of us in a situation
      > where the direction is clear but there is a lot to do, sometimes siturations
      > like that merit a review to simply check everything still makes sense and we
      > should proceed rather than waste a large amount of work proceeding only to find
      > a review would have negated that work as irrelevant, unnecessary or otherwise.
      > Ultimately this is all about progressing as quickly and cheaply as possible to
      > get as much value back as possible whilst managing the risks.
  - **The gap.** `REVIEW.md` § *Review the design, not only the build* rests on his
    ruling of 2026-07-18 and argues for the earliest review. It never says a build must
    wait, and never says when it need not. Sessions have read it as "wait": one text
    search on 2026-12-28 found about 20 board items in three private children that put
    a review before the build. They were not judged one by one, and some will be right.
    The cost is a build idle until the next approved review, and then a second pass on
    the built thing.
  - **Owed:** the rule in `REVIEW.md`, beside that section, and a check that
    `ECONOMICS.md` § *Match the ceremony to the risk* (*don't-stack*) agrees with it.
    Draft wording, ready to use or improve:

    > **Build first, or review first?** A review that is owed is owed either way; this
    > settles only when it runs.
    >
    > - **The direction is clear: build and test without waiting.** Clear means the
    >   goal is fixed, the real options have been weighed, and no open question would
    >   change what gets built. One review then covers the design and the built work
    >   together, and its brief carries what the tests showed, what did not work
    >   included.
    > - **The direction is not clear: review the design first.** The review asks which
    >   options were considered or missed, what each trades off, and whether the
    >   thinking holds.
    > - **The direction is clear but the work ahead is very large: review first** when
    >   a review could show much of it to be irrelevant or unnecessary.
    >
    > A record that makes a build wait names which of the last two it is. With neither
    > named, the build does not wait.
    >
    > **Going live before the review is a separate choice, and it is the principal's.**
    > The session advises him on the risk; he picks: wait for the review, go live now,
    > or go live with no review. Expect many to wait. Going live first needs both:
    >
    > - **The harm can be undone, not only the change.** Ask what could happen while a
    >   fault is live, not whether the setting can be put back. A one-line setting can
    >   be reverted; personal data it leaked, a mail it sent or a file it deleted
    >   cannot. A fault in configuration counts the same as one in code.
    > - **It is shown to be better than what it replaces,** by a test or a
    >   measurement, not by argument.
    >
    > The advice says what could go wrong while it is live, who it would hurt, whether
    > that harm could be undone, how it would be noticed, the way back, and what
    > waiting costs. Then it recommends.
    >
    > This covers only work that owes a review; the rest goes live as it does now. So
    > does switching off something found faulty, which `AUTONOMY.md` already settles.

  - **Beyond his words, and all three now answered** (the last on 2027-01-02), so the rule can be
    written:
    1. *Clear* as defined above, and the default (no reason named, no wait).
       ✅ **Answered 2027-01-02** (decision device, queue run 79165f65; an option's label, so an
       answer and not a ruling): 💬 *"Yes, and build by default (Recommended)"*, to whether clear
       means the goal is fixed, the real options have been weighed and no open question would
       change what gets built.
    2. One review in place of two. He asked for a review after the build; he did not
       say it replaces the design pass.
       ✅ **Answered 2027-01-02.** Asked whether one Fable review after the build is enough to
       cover both the design and the built work. 💬 *"One review (Recommended)"* (decision
       device, a private child's session `3b2d6908`; an option's label, so an answer and not a
       ruling). The option read: *"One pass after building and testing covers the design and the
       result. Half the Fable cost; a design mistake is found only after the build is paid
       for."* Read in that session's transcript before it was written here.
    3. ✅ **Going live before the review: answered the same day.** Asked whether built and
       tested work may go live before its review (decision device), his own words, not
       an option:

       > It depends on the risks. I like your recommended option of if it is undoable
       > but you must consider that widely for example a software defect (doesnt matter
       > if its config or code) that creates a security vulnerability that leaks PII.
       > That personal info leak is undoable but I'm not convinced that you will always
       > consider that. So it will depend on risk and you must advise me on that risk so
       > I can make the best choice, I expect many things will wait for a review, some
       > will go live immediately if its undoable and provably better, and some I might
       > even rule to go lie with no review

       The option he liked read: *"It goes live first only if it can be undone and
       improves on what is there now. Wipes, public releases, and changes that could
       lock you out wait for the review."* In his example the leak is the thing that
       **cannot** be undone; that is the filing session's reading of "undoable" there.
  - **For large clear work,** a small first slice is a third way: build it, review it,
    then the rest. Suggested by the filing session, not his.
  - Doctrine that adds a rule, so its own review is owed once it lands. By the rule
    itself, writing it does not wait for that review.
  - **The pass is `160/2360`.** The bar, asked of the four rules written on 2027-01-02:
    - Commitment: when every session builds, and which model and effort it uses.
    - Worst failure: a session calls an unclear direction clear and builds the wrong thing,
      or puts harmful work live on weak advice.
    - Why the floor misses it: no check reads meaning, and a wrongly clear build looks like
      normal progress.
