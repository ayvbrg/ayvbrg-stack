### UI change

**The gate is the rendered surface.** A UI diff that typechecks tells you nothing about what a person sees.

1. Look at the current state first. Open the running app at the real route with the real data, and capture what it does today. That capture is your baseline, and for a bug it is also the repro.
2. Decide the aesthetic direction before the markup. Call the Skill tool with `frontend-design` for visual direction and typography, `design-taste-frontend` for a build or redesign that has to avoid reading as templated, or `minimalist-ui` when the house style is the warm editorial one. Match the surrounding surface unless the task is to change it.
3. If you are uncertain what it should look like, build variations rather than asking. The **Prototype** playbook puts several radically different takes on one route behind a switcher, and the user picks from the running page.
4. Name the state the surface renders from, per **principle-model-the-domain**. Loading, empty, partial, error, and the long-content case are states, not edge cases, and each one is a thing a person will see.
5. Build it. Delegate with a specific scope and review the diff yourself. An icon, illustration, or other generated asset the surface needs comes from calling the Skill tool with `genmedia` rather than a placeholder.
6. Call the Skill tool with `playwright-cli` and drive the real surface. Click it, resize it, run it in both appearances, and check the states from step 4. Compare against the step 1 baseline. A screenshot you did not look at is not verification, and a blank screenshot passes a lazy gate.
7. Behind a flag, verify both sides of the flag. The off path is the one that ships to everyone.
8. Run **Opening a PR**. Attach the before and after captures.

**Reply.** What changed on screen, the states you drove, the captures, and what you could not reach.
