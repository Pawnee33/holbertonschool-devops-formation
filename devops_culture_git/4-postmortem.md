# When prod breaks: chase the cause, not the culprit

## Case study â€” The Friday night incident

*(fictional scenario, for Task 4)*

The team at **PixelCart**, a small online shop, is rolling out its new checkout
page. Here is what happened, as later reconstructed.

**Friday, 5:40 pm.** Karim wants to ship a fix the marketing team has been asking
for before the weekend. There is no automated pipeline: deploying means logging
into the production server over SSH, copying the files by hand, then editing the
configuration file directly on the server.

**5:52 pm.** Karim changes a configuration value (the database URL) but leaves a
typo in it. There is no test environment identical to production; he tested
"more or less" on his own machine.

**6:05 pm.** Karim leaves for the weekend. Nobody is actively watching the site,
and there is no automated alerting.

**8:30 pm.** A customer reports on social media that checkout is failing. The post
spreads. Nobody on the team sees it until the next morning.

**Saturday, 9:15 am.** InÃ¨s, unofficially on call, discovers the complaints. She
does not have access to the server and does not know what was deployed: there is
no record of what changed, and no simple way to roll back.

**Saturday, 11:40 am.** After reaching Karim, identifying the typo, and fixing the
file by hand, service is restored. The toll: around 15 hours of checkout downtime
over a weekend, and a chunk of lost revenue.

## Post-mortem : 

### Factual timeline :

* Occured : The outage began on Friday at 5.52 pm, caused by a typo in the database URL.

* Detected : At 8.30 pm, a customer reported the problem. It was on Saturday at 9.15 am that Inès discovered the complaints and did not have access to the server. She did not know what had changed.

* Resolved : Saturday, 11:40 am. The team reached Karim, found the typo and fixed the file by hand. Service was restored. Checkout was broken for about 18 hours.

### The systemic causes :

* The company does not have an automated pipeline.

* Configuration changes are made directly on the server.

* Files must be copied manually.

* There is no test environment identical to the production environment.

* There are no automated alerts.

* There is no change history.

* There is no simple way to roll back to the previous version.

* Only one person has access to the production server.

### The 3 priority actions : 

* Set up an automated pipeline (testing, deploying the configuration via Git) that allows for a one-click rollback.
This would make it possible to detect errors before deployment on the server.

* Set up an automated alert.
This enables staff to be alerted if there is a problem and allows them to rectify it quickly.

* Create an official on-call rotation and give the on-call person access to production.
This allows the person to act quickly and revert to the previous version whilst they try to identify the problem.

### The DORA metric :

* No change history. This degrades Time to restore metric. Nobody knew what had been deployed, so finding the cause took longer.

* No simple way to roll back to the previous version. This degrades Time to restore metric. It takes much longer to get production up and running again whilst we try to identify the problem.

* No test environment identical to the production environment. This degrades Change failure rate. It increases the percentage of deployments that cause issues in production.

* No automated pipeline. This degrades Deployment frequency and lead time for changes. Every deployment is slow and risky by hand, so the team deploys less often and changes take longer to reach production.
