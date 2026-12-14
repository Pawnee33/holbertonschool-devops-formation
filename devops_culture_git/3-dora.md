# How do you know a team is any good? You measure.

Q1. Match each DORA metric to its definition (deployment frequency, lead time for changes, change failure rate, time to restore / MTTR).

* Deployment frequency : Deployment frequency measures how often a team ships changes to production (daily, weekly, monthly…). It also shows the level of risk, the more often we deploy, the smaller the changes are, the less often we deploy, the bigger the changes are.

* Lead time for changes : The time between when a change is committed, which goes through several validation stages, and when it reaches production.

* Change failure rate : This is the percentage of deployments that cause issues in production, so they need to be fixed quickly, either by reverting to the previous version or by applying a quick fix.

* Time to restore : That's how long it takes for everything to get back to normal after a deployment that brought production to a standstill.

Q2. A team deploys once a quarter. Which metric is poor?

* Deployment frequency is poor because the frequency isn't frequent and each deployment contains a lot of changes at once.
This makes it riskier, and when something breaks, it is harder to find what caused it.

Q3. You shorten the time between merging a PR and shipping it to production. Which metric improves?

* Lead time for changes improves. The time between merging and shipping is part of the lead time, so if we shorten it, the lead time decreases too.

Q4. 1 deployment out of 4 causes an incident. Which metric is this, and is a high value good or bad?

* This is the change failure rate. Here it is 25%. A high value is bad because it means many deployments break production and need urgent fixes.

Q5. What does the acronym CALMS stand for?

* The acronym CALMS stands for Culture, Automation, lean, Measurement, and Sharing.

Q6. True or false: "elite" teams deploy less often but in bigger batches. Justify your answer.

* False. Elite teams deploy more often, in small batches. DORA recommends reducing the size of changes because small changes are easier to fix when something breaks. Top performers do well on all the metrics, so they are both fast and stable.

Q7. Which practice improves MTTR the most?

* [ ] (a) more manual approval steps
* [x] (b) monitoring and alerting plus automated rollback (detect the problem quickly and bring back the previous version without waiting).
* [ ] (c) batching deployments once a month

Q8. Among the 4 DORA metrics, which measure throughput and which measure stability?

* Throughput is measured by deployment frequency and lead time for changes. Stability is measured by change failure rate and time to restore.

Q9. Why do we run blameless post-mortems?

* We run blameless post-mortems because everyone can make mistakes. When people are not afraid of being blamed, they tell the truth about what happened. This helps the team find the real cause in the system, like a missing test or a risky step, and fix it so it does not happen again.
