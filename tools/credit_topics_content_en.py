"""English guides on two credit-risk searches (2026-11-26): credit cutoff optimization and reject inference analysis.
Worked examples use round, clearly labeled illustrative numbers (no client data). Thorcast facts = what thorcast.ai
already publishes (blog-12 for reject inference, the decision-layer text of the credit scoring guide). No prices."""

DATE = "2026-11-26"

CUTOFF = dict(
    FILE="credit-cutoff-optimization.html",
    TITLE="Credit Cutoff Optimization: Set the Optimal Score Cutoff (Calculator)",
    DESC=("Credit cutoff optimization step by step: the break-even PD formula, a worked example, a free cutoff calculator, "
          "cut-off rate vs bad rate, swap-set analysis and segment cutoffs."),
    H1="Credit cutoff optimization: how to set the score cutoff that maximizes profit",
    TAG="GUIDE",
    META="Thorcast.AI · Updated November 27, 2026 · 10 min read",
    MODIFIED="2026-11-27",
    DEF=("<strong>Credit cutoff optimization</strong> is choosing the score threshold that separates approved from declined "
         "applicants so that expected profit is as high as possible within the lender's risk appetite. The core rule: approve an "
         "applicant when their calibrated probability of default is below the <strong>break-even PD = margin ÷ (margin + loss)</strong>. "
         "<a href=\"#calculator\">Try the calculator</a>."),
    CRUMB="Credit cutoff optimization",
    ABOUT="Credit score cutoff optimization",
    SECTIONS=[
        (None,
         "<p>A credit model ranks applicants by risk. The <strong>cutoff</strong> turns that ranking into a decision: approve "
         "everyone above it, decline everyone below. It is the single number in the credit process that moves the most money, "
         "and it is often the one chosen with the least analysis. This guide explains how to set it with numbers, step by step, "
         "for risk, credit policy and finance teams in banks, lenders, fintechs and retail finance companies.</p>"
         "<p>The figures in the examples are <strong>illustrative</strong>: round numbers chosen to show the method, not data "
         "from any portfolio.</p>"),
        ("What the cutoff decides",
         "<p>Moving the cutoff trades two errors against each other. Set it higher and you approve fewer applicants and lose "
         "fewer loans to default, but you also turn away customers who would have paid. Set it lower and you capture more revenue "
         "at the price of more losses. The two numbers people usually look at are:</p><ul>"
         "<li><strong>Cut-off rate (approval rate):</strong> the share of applicants that score above the cutoff. A cut-off rate "
         "of 60% means six out of ten applicants are approved. Some teams use “cut-off rate” for the rejected share instead; "
         "say which one you mean in every report.</li>"
         "<li><strong>Bad rate of the approved:</strong> the share of approved loans expected to default within the outcome "
         "window (for example, 90 days past due within 12 months).</li></ul>"
         "<p>Neither number tells you where to stop. Profit does.</p>"),
        ("Step 1: the break-even probability of default",
         "<p>For a single applicant, approving makes sense when the expected gain is larger than the expected loss:</p>"
         "<p><strong>Expected profit = (1 − PD) × margin − PD × loss</strong></p>"
         "<p>where <em>PD</em> is the probability of default the model gives that applicant, <em>margin</em> is what you earn "
         "on a loan that is repaid (interest and fees net of funding and operating cost) and <em>loss</em> is what you lose on "
         "one that defaults (exposure × loss given default, net of recoveries). Setting the expected profit to zero gives the "
         "<strong>break-even PD</strong>:</p>"
         "<p><strong>Break-even PD = margin ÷ (margin + loss)</strong></p>"
         "<p>Illustrative example: a loan of 1,000 earns a margin of 150 if repaid and loses 650 if it defaults. The break-even "
         "PD is 150 ÷ 800 = 18.75%. Every applicant with a PD below 18.75% adds expected profit; every applicant above it "
         "destroys it. The optimal cutoff is the score where the PD crosses that line, provided the model is calibrated.</p>"),
        ("Step 2: a worked example",
         "<p>Take 10,000 applicants split into five risk bands of 2,000 each, with the same economics as above "
         "(illustrative numbers):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Approve bands</th><th>Cut-off rate</th>"
         "<th>Bad rate of approved</th><th>Expected profit</th></tr></thead><tbody>"
         "<tr><td>A only (PD 2%)</td><td>20%</td><td>2.0%</td><td>268,000</td></tr>"
         "<tr><td>A–B (PD up to 5%)</td><td>40%</td><td>3.5%</td><td>488,000</td></tr>"
         "<tr><td>A–C (PD up to 10%)</td><td>60%</td><td>5.7%</td><td>628,000</td></tr>"
         "<tr><td>A–D (PD up to 18%)</td><td>80%</td><td>8.8%</td><td><strong>640,000</strong></td></tr>"
         "<tr><td>All (PD up to 32%)</td><td>100%</td><td>13.4%</td><td>428,000</td></tr>"
         "</tbody></table></div>"
         "<p>Profit peaks when approving bands A to D. Band D adds very little (12,000 across 2,000 loans) because its PD of "
         "18% sits just below the break-even of 18.75%; band E, at 32%, loses 212,000. Two lessons follow:</p><ul>"
         "<li>The bands near the break-even point decide almost nothing in profit but a lot in volume and risk. That is where "
         "risk appetite, capital and strategy come in.</li>"
         "<li>The optimum is fragile. If the loss on a default rises from 650 to 700, the break-even PD falls to 17.6% and band "
         "D turns negative: the best cutoff moves up to A–C. The cutoff has to follow the economics, not the other way round.</li></ul>"),
        ("Step 3: check the constraints",
         "<p>The profit-maximizing cutoff is the starting point, not the final answer. Before setting it, check:</p><ul>"
         "<li><strong>Risk appetite:</strong> a maximum bad rate or expected loss the board has approved.</li>"
         "<li><strong>Capital and funding:</strong> how much volume the balance sheet can take.</li>"
         "<li><strong>Volume targets:</strong> growth goals may justify approving a marginal band on purpose, with its cost made explicit.</li>"
         "<li><strong>Regulation and fairness:</strong> rules on affordability, responsible lending and explainable declines.</li>"
         "<li><strong>Calibration:</strong> the break-even logic only works if a predicted PD of 10% really means about 10 defaults "
         "in 100. Check calibration on recent, out-of-time data.</li></ul>"),
        ("Step 4: swap-set analysis when you change the model",
         "<p>When a new model replaces the current one, compare the two policies applicant by applicant, at the same "
         "cut-off rate:</p><ul>"
         "<li><strong>Swap-ins:</strong> applicants the new model approves and the old one declined.</li>"
         "<li><strong>Swap-outs:</strong> applicants the old model approved and the new one declines.</li></ul>"
         "<p>The new model is better if the swap-ins are less risky than the swap-outs. The catch: you only observe outcomes "
         "for the swap-outs, because the swap-ins were declined in the past. Their performance has to be estimated, which is "
         "exactly the job of <a href=\"reject-inference-analysis.html\">reject inference</a>, or measured with a small "
         "controlled test below the old cutoff.</p>"),
        ("Step 5: one cutoff or several",
         "<p>A single cutoff assumes every applicant has the same economics. Often they don't: margins, loan sizes and recoveries "
         "differ by product, channel and segment. Setting a cutoff per segment, each from its own break-even PD, usually adds "
         "profit at the same overall risk. Keep the number of segments small enough to explain and to monitor, and document why "
         "each one exists.</p>"),
        ("Step 6: review it on a schedule",
         "<p>A cutoff that was optimal six months ago may not be today. Review it when funding costs, prices, loss severity, "
         "the applicant mix or the macroeconomic outlook change, and at least every quarter. Monitor the approval rate, the "
         "early-default rate of recent vintages and the calibration of the score: a drift in any of them is a signal to "
         "recompute the cutoff.</p>"),
        ("Common mistakes",
         "<ul><li>Choosing the cutoff by approval rate (“we approve 60%”) with no link to economics.</li>"
         "<li>Using an uncalibrated score as if it were a probability.</li>"
         "<li>Measuring the new policy only on applicants the old policy approved.</li>"
         "<li>Keeping the same cutoff after prices or funding costs change.</li>"
         "<li>Setting the cutoff in a spreadsheet nobody can audit later.</li></ul>"),
        ("How Thorcast handles it",
         "<p>In Thorcast the step from score to decision is done with <strong>decision layers</strong>. The preconfigured "
         "<strong>Thorcast Decision Layers</strong> include the origination cutoff: you enter the economics of your policy, "
         "such as what you earn on a loan that is repaid and what you lose on one that defaults, and see approval, risk and "
         "profit at every cutoff, side by side. When the decision doesn't fit a standard layer, for example different rules "
         "by segment, you describe it to MJÖ in plain language and the agent builds a <strong>Customized Decision Layer</strong> "
         "for you to review and approve.</p>"
         "<p>The cutoff is then recalculated from the same inputs whenever the economics change, and the inputs and results "
         "stay documented for the risk committee and the validator.</p>"),
    ],
    FAQ=[
        ("What is credit cutoff optimization?",
         "It is the process of choosing the credit score threshold that maximizes expected profit within the lender's risk "
         "appetite, capital and regulatory constraints. It starts from the break-even probability of default, margin ÷ "
         "(margin + loss), and is checked with a profit table by score band."),
        ("What is a credit score cutoff?",
         "It is the score threshold that separates the applicants a lender approves from the ones it declines. Applicants "
         "scoring above the cutoff are approved, or sent to the next step of the process; the rest are declined."),
        ("What is the cut-off rate?",
         "Usually, the approval rate at a given cutoff: the share of applicants who score above it. Some teams use it for the "
         "share that is rejected, so always state the definition next to the number."),
        ("How do you calculate the optimal cutoff?",
         "Compute the break-even probability of default, margin ÷ (margin + loss), and approve the applicants whose calibrated "
         "PD is below it. Then adjust for risk appetite, capital, volume targets and regulation, and check the result with a "
         "profit table by score band."),
        ("How often should the cutoff be reviewed?",
         "Whenever the economics change (prices, funding cost, loss severity) or the applicant mix shifts, and at least "
         "quarterly. Track approval rate, early defaults and calibration to know when to recompute it."),
        ("What is the relationship between the cutoff and reject inference?",
         "Lowering the cutoff means approving applicants your past policy declined, whose outcomes you never observed. Reject "
         "inference estimates how they would have performed, so the new cutoff is not set on a biased sample."),
    ],
    MORE=[
        ("credit-decisioning-software.html", "Credit decisioning software: how to choose one"),
        ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay and who to contact first"),
        ("reject-inference-analysis.html", "Reject inference analysis: a step-by-step guide"),
        ("blog-03.html", "Beyond the score: why the cutoff decision is where the money is"),
        ("blog-12.html", "Reject inference in credit scoring: methods and pitfalls"),
        ("how-to-choose-credit-scoring-software.html", "How to choose credit scoring software"),
        ("ai-credit-scoring.html", "AI credit scoring with alternative data"),
        ("tutorials.html", "Video tutorials"),
    ],
)

REJECT = dict(
    FILE="reject-inference-analysis.html",
    TITLE="Reject inference analysis: step-by-step guide with example — Thorcast.AI",
    DESC=("How to run a reject inference analysis in credit scoring: data you need, a worked parcelling example, how to "
          "choose the method, how to validate the result and what to document for model validation."),
    H1="Reject inference analysis: a step-by-step guide with a worked example",
    TAG="GUIDE",
    META="Thorcast.AI · Updated November 26, 2026 · 9 min read",
    CRUMB="Reject inference analysis",
    ABOUT="Reject inference in credit scoring",
    SECTIONS=[
        (None,
         "<p>An application scorecard learns from the loans you granted, but it is used on everyone who applies. "
         "<strong>Reject inference</strong> estimates how the declined applicants would have performed, so the new model is "
         "not trained only on the people your old policy let through. Our article on "
         "<a href=\"blog-12.html\">reject inference methods and pitfalls</a> explains why the problem exists and the main "
         "techniques. This guide is the practical part: how to run the analysis, step by step, with a worked example.</p>"
         "<p>The numbers in the example are <strong>illustrative</strong>, chosen to show the method.</p>"),
        ("Step 1: assemble the through-the-door sample",
         "<p>You need every application in the period, not just the loans:</p><ul>"
         "<li>An application identifier and date.</li>"
         "<li>The <strong>decision</strong>: approved or declined. Treat applicants who were approved but did not take the "
         "loan separately; they are neither good nor bad.</li>"
         "<li>The <strong>outcome</strong> for the approved ones, with a fixed definition and window (for example, 90 days past "
         "due within 12 months).</li>"
         "<li>The same predictor variables for approved and declined applicants, captured at application time.</li></ul>"
         "<p>If the declined applicants lack the variables, or were filtered out of the data warehouse, reject inference is not "
         "possible. Fixing that data gap is the first deliverable.</p>"),
        ("Step 2: build the preliminary score",
         "<p>Train a model on the approved applicants only (the “known good/bad” model), or use an existing score you trust. "
         "Its job is to rank the declined applicants by risk. Check that it ranks well on an out-of-time sample of approved "
         "applicants before using it to infer anything.</p>"),
        ("Step 3: infer the outcomes (worked parcelling example)",
         "<p>Score everyone, approved and declined, and group them into risk bands. For each band, take the observed bad rate "
         "of the approved applicants and assign the declined ones a higher bad rate, because within the same band they are "
         "usually riskier. Here the inflation factor is 1.5:</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Band</th><th>Approved</th>"
         "<th>Observed bad rate</th><th>Declined</th><th>Inferred bad rate (×1.5)</th><th>Inferred bads</th></tr></thead><tbody>"
         "<tr><td>1 (lowest risk)</td><td>4,000</td><td>2%</td><td>200</td><td>3%</td><td>6</td></tr>"
         "<tr><td>2</td><td>3,000</td><td>4%</td><td>400</td><td>6%</td><td>24</td></tr>"
         "<tr><td>3</td><td>2,000</td><td>7%</td><td>800</td><td>10.5%</td><td>84</td></tr>"
         "<tr><td>4</td><td>800</td><td>12%</td><td>1,200</td><td>18%</td><td>216</td></tr>"
         "<tr><td>5 (highest risk)</td><td>200</td><td>20%</td><td>1,400</td><td>30%</td><td>420</td></tr>"
         "<tr><td>Total</td><td>10,000</td><td>4.8%</td><td>4,000</td><td>18.8%</td><td>750</td></tr>"
         "</tbody></table></div>"
         "<p>In <em>parcelling</em>, 750 of the 4,000 declined applicants are labeled bad, at random within each band in those "
         "proportions, and the rest good. In <em>fuzzy augmentation</em>, every declined applicant enters twice, once as good "
         "and once as bad, weighted by the inferred probabilities. Either way, the training sample grows from 10,000 to 14,000 "
         "records and its bad rate rises from 4.8% to 8.8%, closer to the population the model will actually score.</p>"),
        ("Step 4: choose the method",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Situation</th><th>Reasonable choice</th></tr></thead><tbody>"
         "<tr><td>Few declines, or the old policy was close to random in the region you care about</td><td>Train on approved only and document why</td></tr>"
         "<tr><td>A preliminary score you trust and enough applicants per band</td><td>Parcelling</td></tr>"
         "<tr><td>You want to carry the uncertainty instead of forcing hard labels</td><td>Fuzzy augmentation</td></tr>"
         "<tr><td>Bureau outcomes of declined applicants who got credit elsewhere</td><td>Use those real outcomes first, infer only the rest</td></tr>"
         "<tr><td>Room for a small controlled test below the cutoff</td><td>Run it: observed outcomes beat any inference</td></tr>"
         "</tbody></table></div>"),
        ("Step 5: set the parameters with care",
         "<ul><li><strong>Bands:</strong> quantile bands keep their sizes even; equal-width bands follow the score scale. Set a "
         "minimum number of records per band.</li>"
         "<li><strong>Inflation factor:</strong> justify it with what the business knows about declined applicants, or with "
         "bureau data. Test a range, not a single value.</li>"
         "<li><strong>Weight of the declined population:</strong> it controls how much the inference moves the final model.</li>"
         "<li><strong>Calibration and caps:</strong> calibrate the preliminary probabilities (Platt scaling or isotonic "
         "regression) and cap extreme values so they don't dominate.</li></ul>"),
        ("Step 6: validate the result",
         "<p>Reject inference cannot be validated on the inferred records themselves. These checks are what an analyst or "
         "validator should see:</p><ul>"
         "<li><strong>Test on real outcomes only.</strong> Inferred records go into training, never into the test set or a "
         "cross-validation test fold.</li>"
         "<li><strong>Compare with the approved-only model</strong> on the same out-of-time test sample: performance should "
         "not fall, and the ranking of the approved population should stay stable.</li>"
         "<li><strong>Sanity-check the inferred bad rate:</strong> above the approved bad rate in every band, rising with risk, "
         "and consistent with any bureau evidence.</li>"
         "<li><strong>Sensitivity:</strong> rerun with other inflation factors and weights. If the final model changes a lot, "
         "the inference is driving the result and needs a stronger justification.</li>"
         "<li><strong>Swap-set review:</strong> look at who the new model would approve that the old one declined, at the same "
         "approval rate. That is where the inference matters, and where the "
         "<a href=\"credit-cutoff-optimization.html\">cutoff decision</a> is made.</li></ul>"),
        ("Step 7: document the decision",
         "<p>Model validation will ask why the model approves profiles the old policy declined. Write down the declined population "
         "used, the preliminary score, the method and its parameters, the inferred bad rate per band, the comparison with the "
         "approved-only model and the reasons for the final choice, including the choice not to use reject inference.</p>"),
        ("How Thorcast handles it",
         "<p>In Thorcast, reject inference is an optional step between data preparation and modeling. It appears when the target "
         "is binary and a declined population has been declared, with an approval status column. It supports parcelling and "
         "fuzzy augmentation, with the preliminary score generated automatically or taken from an existing score, and settings "
         "for bands, banding method, minimum records per band, weight of the declined population, probability caps and "
         "calibration.</p>"
         "<p>Before anything changes, a preview compares the approved-only dataset with the augmented one: records, observed "
         "bads, inferred bads, bad rates and a summary per band, with warnings. You decide whether to use it. Inferred rows are "
         "used for training only, so every reported metric is computed on real outcomes.</p>"),
    ],
    FAQ=[
        ("What is reject inference analysis?",
         "It is the process of estimating how declined credit applicants would have performed and adding them to the training "
         "data, to correct the selection bias of a sample made only of approved loans."),
        ("Which reject inference method is best?",
         "There is no universal winner. Parcelling and fuzzy augmentation are the most used because they are explainable. "
         "Real outcomes, from bureau data or a controlled test, beat any inference when you can get them."),
        ("Does reject inference always improve the model?",
         "No. It replaces missing outcomes with assumptions, and the academic evidence on its gains is mixed. Use it as a "
         "documented, tested decision and compare it with the approved-only model on real outcomes."),
        ("What does “rejected by scoring” mean?",
         "It means an application was declined because its credit score fell below the lender's cutoff. The score estimates the "
         "risk of not repaying from the applicant's data; each lender sets its own cutoff, so the same person can be declined "
         "by one lender and approved by another."),
        ("Can inferred records be used to measure the model?",
         "No. They belong in training only. Measuring a model on inferred outcomes grades it on its own assumptions."),
    ],
    MORE=[
        ("blog-12.html", "Reject inference in credit scoring: methods and pitfalls"),
        ("credit-cutoff-optimization.html", "Credit cutoff optimization: how to set the score cutoff"),
        ("how-to-choose-credit-scoring-software.html", "How to choose credit scoring software"),
        ("ai-credit-scoring.html", "AI credit scoring with alternative data"),
        ("blog-07.html", "Explainable AI for credit scoring: what regulators ask"),
        ("tutorials.html", "Video tutorials"),
    ],
)

COLLECT = dict(
    FILE="collections-model-propensity-to-pay.html",
    TITLE="Collections Model: Propensity to Pay and Who to Contact First (Guide)",
    DESC=("How to build a collections model: propensity to pay, contact success and payment arrangements, a worked example "
          "with capacity and costs, roll rates by delinquency stage and how to measure the result."),
    H1="Collections model: propensity to pay and who to contact first",
    TAG="GUIDE",
    META="Thorcast.AI · Updated November 30, 2026 · 9 min read",
    MODIFIED="2026-11-30",
    CRUMB="Collections model",
    ABOUT="Collections and recovery models",
    VIDEO=dict(src="assets/use-cases/banking/02-cobranza-recuperacion.en.mp4", poster="assets/use-cases/banking/02-cobranza-recuperacion-cover.en.jpg",
               name="AI collections model: recover more with the same team",
               cap="Use case video: who to contact with the same collections team. Illustrative example."),
    DEF=("A <strong>collections model</strong> predicts which past-due accounts will pay, and whether a contact or an offer changes "
         "the outcome, so the team spends its limited calls, messages and payment plans where they recover the most net value. "
         "The core rule: treat an account when <strong>extra recovery × value &gt; cost of the action</strong>."),
    SECTIONS=[
        (None,
         "<p>Every collections team works with a fixed capacity: a number of agents, calls per day and payment plans it can offer. "
         "A collections model decides how to use that capacity. Done well, it recovers more with the same team; done badly, it "
         "spends calls on customers who would have paid anyway and leaves the ones who needed a nudge untouched.</p>"
         "<p>This guide is for collections, risk and operations teams in banks, lenders, fintechs, telcos and utilities. "
         "The figures in the examples are <strong>illustrative</strong>: round numbers chosen to show the method.</p>"),
        ("Three questions, three models",
         "<ul><li><strong>Propensity to pay:</strong> will this account pay, or cure, within the outcome window?</li>"
         "<li><strong>Contact success:</strong> will we reach the right person on this channel and at this time?</li>"
         "<li><strong>Arrangement acceptance:</strong> if we offer a payment plan, will the customer accept and keep it?</li></ul>"
         "<p>Each one answers a different operational decision: whom to prioritize, how to reach them and what to offer. "
         "Most teams start with propensity to pay and add the other two as the strategy matures.</p>"),
        ("Step 1: segment by delinquency stage",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Stage</th><th>Typical goal</th><th>Main lever</th></tr></thead><tbody>"
         "<tr><td>Early (1–30 days past due)</td><td>Cure before the account rolls to the next bucket</td><td>Reminders, digital channels, a well-timed call</td></tr>"
         "<tr><td>Mid (31–90 days)</td><td>Recover and keep the customer</td><td>Payment arrangements and agent calls</td></tr>"
         "<tr><td>Late (90+ days, charge-off)</td><td>Maximize recovery net of cost</td><td>Settlements, external agencies, legal action</td></tr>"
         "</tbody></table></div>"
         "<p>The <strong>roll rate</strong> (the share of accounts that move to a worse bucket each month) is the basic health "
         "measure of each stage. A model per stage usually beats one model for the whole portfolio, because the behavior and the "
         "levers are different.</p>"),
        ("Step 2: define the target and gather the data",
         "<p>Fix one outcome per model and one window, for example “pays at least the minimum due within 30 days” or “returns to "
         "current within 60 days”. Then build the data as of the moment the decision is made:</p><ul>"
         "<li>Payment history, days past due, balance, roll history and previous promises to pay.</li>"
         "<li>Contact history: attempts, channels, times of day and results.</li>"
         "<li>Customer and product data: tenure, products held, income or usage indicators.</li>"
         "<li>External data where allowed, such as bureau updates or the validity of contact details.</li></ul>"
         "<p>Leave out anything recorded after the decision date; it inflates the model in testing and fails in production.</p>"),
        ("Step 3: rank by extra value, not by who pays",
         "<p>Ranking by plain propensity to pay sends agents to the customers most likely to pay, and many of them would have paid "
         "without a call. What matters is the <strong>extra</strong> recovery the action causes. Illustrative example with 5,000 "
         "contacts a month, a recovered value of 600 per successful case and a cost of 15 per contact (75,000 in total):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Who gets the 5,000 contacts</th><th>Extra accounts recovered</th>"
         "<th>Extra value</th><th>Net of contact cost</th></tr></thead><tbody>"
         "<tr><td>Random selection</td><td>125</td><td>75,000</td><td>0</td></tr>"
         "<tr><td>Highest propensity to pay first</td><td>180</td><td>108,000</td><td>33,000</td></tr>"
         "<tr><td>Highest expected extra value first</td><td>320</td><td><strong>192,000</strong></td><td><strong>117,000</strong></td></tr>"
         "</tbody></table></div>"
         "<p>Same team, same cost, more than three times the net result. The break-even rule is simple: an account is worth a "
         "contact when the extra probability of payment times the value is larger than the cost; here, 15 ÷ 600 = 2.5 percentage "
         "points of extra probability.</p>"),
        ("Step 4: payment arrangements",
         "<p>An arrangement trades part of the balance or more time for a higher chance of recovery and a customer you keep. "
         "The model should predict both acceptance and compliance: an accepted plan that breaks in the second month is worth little. "
         "Offer it where expected recovery plus the value of keeping the customer exceeds what you give up, and track kept "
         "arrangements, not only accepted ones.</p>"),
        ("Step 5: measure with a control group",
         "<p>Keep a small, random control group under the current strategy, or run the new model as a challenger on part of the "
         "portfolio. Compare recovery, cure rate, roll rates and cost per account recovered between the two groups. Without a "
         "control, a good month looks like a good model.</p>"),
        ("Common mistakes",
         "<ul><li>Calling the customers most likely to pay, who would have paid anyway.</li>"
         "<li>One model for every delinquency stage.</li>"
         "<li>Ignoring capacity: a model that ranks well but recommends more contacts than the team can make.</li>"
         "<li>Counting accepted arrangements instead of kept ones.</li>"
         "<li>Using data recorded after the decision date.</li>"
         "<li>No control group, so the impact cannot be shown to finance or the regulator.</li></ul>"),
        ("How Thorcast handles it",
         "<p>In Thorcast, collections models live in the <strong>Collection &amp; Recovery</strong> family. NORA prepares the data "
         "from plain-language instructions and MJÖ trains and compares the models. Three decision layers turn the score into a "
         "strategy: <strong>Propensity to pay</strong>, <strong>Contact success</strong> and <strong>Arrangement acceptance</strong>. "
         "You enter the expected value of a success, the variable cost per treated account and the number of accounts per year, "
         "and see the net result at every cutoff.</p>"
         "<p>With Champion–Challenger, the new model is compared with the current one at the same cutoff, with the economics of "
         "each, before it reaches production. Sensitive data can stay in your own infrastructure.</p>"),
    ],
    FAQ=[
        ("What is a collections model?",
         "A model that predicts which past-due accounts will pay, and whether contacting them or offering a plan changes the "
         "outcome, so a collections team can decide whom to contact, how and with what offer within its capacity."),
        ("What is propensity to pay?",
         "The probability that a delinquent account pays, or returns to current, within a set window. It ranks accounts for "
         "collections, but the best strategies also estimate how much a contact changes that probability."),
        ("How do you prioritize collection calls?",
         "Rank accounts by the expected extra value of contacting them, net of the cost of the call, and work down the list until "
         "capacity runs out. An account is worth a call when extra probability of payment × value > cost."),
        ("What is a roll rate in collections?",
         "The share of accounts that move from one delinquency bucket to a worse one in a month, for example from 1–30 to 31–60 "
         "days past due. It is the basic measure of how each stage of the collections process is working."),
        ("How do you measure a collections model?",
         "With a random control group or a champion–challenger test on part of the portfolio, comparing recovery, cure rate, roll "
         "rates and cost per account recovered between the new strategy and the current one."),
    ],
    MORE=[
        ("what-is-loan-delinquency.html", "What is loan delinquency? Delinquency rate and calculator"),
        ("credit-cutoff-optimization.html", "Credit cutoff optimization: how to set the score cutoff"),
        ("reject-inference-analysis.html", "Reject inference analysis: a step-by-step guide"),
        ("how-to-predict-customer-churn-banking-insurance-telco.html", "How to predict customer churn"),
        ("ai-credit-scoring.html", "AI credit scoring with alternative data"),
        ("tutorials.html", "Video tutorials"),
    ],
)

CHURNWHAT = dict(
    FILE="what-is-churn.html",
    TITLE="What Is Churn? Churn Rate Formula, Calculator and How to Predict It",
    DESC=("What churn means, how to calculate the churn rate (with a free calculator), monthly vs annual churn, customer vs "
          "revenue churn, and how banks, insurers and telcos predict and reduce it."),
    H1="What is churn? Churn rate, formula and how to predict it",
    TAG="GUIDE",
    META="Thorcast.AI · Updated November 30, 2026 · 7 min read",
    MODIFIED="2026-11-30",
    CRUMB="What is churn",
    ABOUT="Customer churn and churn rate",
    CALC="churn",
    DEF=("<strong>Churn</strong> is the share of customers who stop doing business with you in a period: they cancel a policy, "
         "close an account, switch telco or simply stop buying. The basic formula is <strong>churn rate = customers lost in the "
         "period ÷ customers at the start of the period</strong>. <a href=\"#calculator\">Try the calculator</a>."),
    SECTIONS=[
        (None,
         "<p>Every business loses customers. Churn measures how fast. It is one of the numbers that most directly moves revenue "
         "and profit, because keeping a customer is usually cheaper than winning a new one, and every customer lost takes their "
         "future revenue with them.</p>"),
        ("How to calculate the churn rate",
         "<p><strong>Churn rate = customers lost during the period ÷ customers at the start of the period.</strong></p>"
         "<p>Example: you start the month with 1,000 customers and 50 of them leave. The monthly churn rate is 50 ÷ 1,000 = 5%. "
         "Do not count the new customers who joined during the month in the denominator: they were not there to be lost.</p>"
         "<ul><li><strong>Retention rate</strong> = 1 − churn rate. Here, 95%.</li>"
         "<li><strong>Annual churn from a monthly rate</strong> = 1 − (1 − monthly churn)<sup>12</sup>. A monthly 5% is about "
         "46% a year, not 60%: you cannot simply multiply by twelve.</li>"
         "<li><strong>Average customer lifetime</strong> ≈ 1 ÷ churn rate. At 5% a month, about 20 months.</li></ul>"),
        ("Types of churn",
         "<ul><li><strong>Voluntary churn:</strong> the customer decides to leave, for price, service or a better offer.</li>"
         "<li><strong>Involuntary churn:</strong> the relationship ends without a decision, for example a failed payment or a "
         "lapsed policy.</li>"
         "<li><strong>Customer churn vs revenue churn:</strong> losing ten small customers is not the same as losing one large "
         "one. Revenue churn measures the share of recurring revenue lost.</li>"
         "<li><strong>Silent churn:</strong> in banking and retail, customers often do not close anything; they just stop using "
         "the card or the account. Define churn as inactivity over a set window, for example no transactions in 90 days.</li></ul>"),
        ("Why churn matters",
         "<p>Churn sets how long a customer stays and therefore their <strong>customer lifetime value</strong>. Lowering monthly "
         "churn from 5% to 4% stretches the average lifetime from about 20 to 25 months: a quarter more revenue from the same "
         "customers, with no extra acquisition cost. That is why insurers watch policy lapses, banks watch account and card "
         "attrition, and telcos watch port-outs so closely.</p>"),
        ("How to predict churn",
         "<p>The churn rate tells you how many leave; a churn model tells you <strong>who</strong> is about to leave, early enough "
         "to act. It learns from past customers who left and who stayed, using signals such as falling usage, complaints, "
         "payment delays, contract end dates and price changes, and gives each customer a probability of leaving.</p>"
         "<p>The step-by-step method, with data, metrics and how to target retention offers, is in our guide "
         "<a href=\"how-to-predict-customer-churn-banking-insurance-telco.html\">how to predict customer churn in banking, "
         "insurance and telco</a>.</p>"),
        ("How to reduce churn without wasting offers",
         "<p>Calling every customer at risk is expensive, and some would have stayed anyway. Target the customers where a "
         "retention offer is most likely to change the outcome and where their value is larger than the cost of the offer. "
         "Measure the result against a control group that receives no offer.</p>"),
        ("How Thorcast handles it",
         "<p>In Thorcast, NORA prepares the customer data from plain-language instructions and MJÖ trains and compares churn "
         "models. The <strong>Churn &amp; attrition</strong> decision layer turns the score into a retention plan: you enter the "
         "cost of the retention offer, the contact cost, the expected success rate and a minimum return, and see how many "
         "customers to contact and the net result at every cutoff. Sensitive data can stay in your own infrastructure.</p>"),
    ],
    FAQ=[
        ("What does churn mean?",
         "Churn is when a customer stops doing business with a company: cancels a subscription or policy, closes an account, "
         "switches provider or stops buying. The churn rate is the share of customers lost in a period."),
        ("What is the churn rate formula?",
         "Churn rate = customers lost during the period ÷ customers at the start of the period. With 1,000 customers at the "
         "start of the month and 50 lost, the monthly churn rate is 5%."),
        ("How do you convert monthly churn to annual churn?",
         "Annual churn = 1 − (1 − monthly churn)^12. A 5% monthly churn equals about 46% a year, not 60%, because each month "
         "applies to the customers who are left."),
        ("What is the difference between churn rate and retention rate?",
         "They add up to 100%. If the churn rate is 5% in a period, the retention rate is 95%."),
        ("How can you predict which customers will churn?",
         "With a churn prediction model trained on past customers who left and who stayed. It scores every current customer "
         "with a probability of leaving, so retention efforts go to those at risk while there is still time."),
    ],
    MORE=[
        ("churn-prediction-software.html", "Churn prediction software: how to choose one"),
        ("how-to-predict-customer-churn-banking-insurance-telco.html", "How to predict customer churn in banking, insurance and telco"),
        ("customer-churn-prediction-model.html", "Customer churn prediction model"),
        ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay"),
        ("tutorials.html", "Video tutorials"),
    ],
)

DELINQ = dict(
    FILE="what-is-loan-delinquency.html",
    TITLE="What Is Loan Delinquency? Delinquency Rate Formula, Calculator and How to Predict It",
    DESC=("What loan delinquency means for a lender, how to calculate the delinquency rate and NPL ratio (with a free calculator), "
          "days-past-due buckets, roll rates, and how to predict and reduce it with AI."),
    H1="What is loan delinquency? Delinquency rate, formula and how to predict it",
    TAG="GUIDE",
    META="Thorcast.AI · Updated November 30, 2026 · 7 min read",
    MODIFIED="2026-11-30",
    CRUMB="What is loan delinquency",
    ABOUT="Loan delinquency and delinquency rate",
    CALC="delinq",
    DEF=("<strong>Loan delinquency</strong> is when a borrower misses a payment by its due date. For a lender, the "
         "<strong>delinquency rate</strong> is the share of the portfolio that is past due: <strong>delinquency rate = past-due "
         "balance ÷ total portfolio balance</strong>, usually measured at 30 and 90 days past due. "
         "<a href=\"#calculator\">Try the calculator</a>."),
    SECTIONS=[
        (None,
         "<p>Every lender lives with some late payments. Delinquency measures how much of the portfolio is late and how late. "
         "It is the earliest visible sign of credit losses: a loan that is 90 days late today is very likely to be tomorrow's "
         "charge-off. This guide looks at delinquency from the lender's side: how to measure it, read it and predict it.</p>"),
        ("How to calculate the delinquency rate",
         "<p><strong>Delinquency rate = balance of loans past due ÷ total portfolio balance.</strong></p>"
         "<p>Example: a portfolio of 10,000,000 has 600,000 in loans 30 or more days past due. The 30+ delinquency rate is "
         "600,000 ÷ 10,000,000 = 6%. If 350,000 of that is 90 or more days past due, the 90+ rate is 3.5%.</p>"
         "<ul><li><strong>By balance or by count:</strong> the balance view shows the money at risk; the count view shows how "
         "many customers are in trouble. Report both.</li>"
         "<li><strong>30+ days:</strong> an early signal. Many of these loans still cure.</li>"
         "<li><strong>90+ days (non-performing loans, NPL):</strong> the most common market indicator. Few of these loans "
         "return to normal, so they drive provisions and losses.</li>"
         "<li><strong>Expected loss on the 90+ balance</strong> ≈ 90+ balance × (1 − expected recovery rate).</li></ul>"),
        ("Days-past-due buckets and roll rates",
         "<p>Lenders group late loans by <strong>days past due (DPD)</strong>: current, 1–29, 30–59, 60–89 and 90+. The "
         "<strong>roll rate</strong> is the share of loans that move from one bucket to the next in a month, for example from "
         "30–59 to 60–89. The <strong>cure rate</strong> is the share that pays and goes back to current.</p>"
         "<p>Roll rates tell you where to act: if most loans that reach 60 days end up in 90+, collections must work earlier.</p>"),
        ("Delinquency vs default",
         "<ul><li><strong>Delinquency</strong> starts the day after a missed payment. It can be temporary.</li>"
         "<li><strong>Default</strong> is the definition a lender uses to call a loan bad, very often 90 days past due. It is "
         "what credit scoring models predict.</li>"
         "<li><strong>Charge-off</strong> is the accounting step of writing the loan off as a loss.</li></ul>"),
        ("Read delinquency by vintage, not only in total",
         "<p>A total delinquency rate mixes old and new loans. When the portfolio grows fast, new loans that have not had time "
         "to go late make the rate look better than it is. <strong>Vintage analysis</strong> groups loans by origination month "
         "and compares their delinquency at the same age, so you can see whether recent approvals are better or worse.</p>"),
        ("How to predict delinquency",
         "<p>There are two moments to predict it:</p>"
         "<ul><li><strong>At origination:</strong> a credit scoring model estimates each applicant's probability of default, and the "
         "<a href=\"credit-cutoff-optimization.html\">cutoff</a> decides how much risk to accept. "
         "<a href=\"reject-inference-analysis.html\">Reject inference</a> corrects the bias of training only on approved loans.</li>"
         "<li><strong>During the life of the loan:</strong> a behavior model uses payment history, balance use and other signals "
         "to flag customers likely to fall behind in the next months, before the first missed payment.</li></ul>"),
        ("How to reduce delinquency",
         "<p>Approve with a calibrated model and an explicit cutoff, contact early the customers most likely to roll, and order "
         "collections by <a href=\"collections-model-propensity-to-pay.html\">propensity to pay</a> so each contact goes where it "
         "changes the result. Always measure against a control group.</p>"),
        ("How Thorcast handles it",
         "<p>In Thorcast, NORA prepares the portfolio data from plain-language instructions and MJÖ trains and compares scoring, "
         "behavior and collections models. Decision layers turn the scores into a cutoff or a contact plan, and alternative data "
         "can improve the prediction for customers with little credit history. Sensitive data can stay in your own infrastructure.</p>"),
    ],
    FAQ=[
        ("What does loan delinquency mean?",
         "A loan is delinquent when the borrower misses a payment by its due date. It stays delinquent until the overdue amount "
         "is paid. The delinquency rate is the share of the portfolio that is past due."),
        ("What is the delinquency rate formula?",
         "Delinquency rate = balance of loans past due ÷ total portfolio balance. With a portfolio of 10,000,000 and 600,000 "
         "past due 30 days or more, the 30+ delinquency rate is 6%."),
        ("What is the difference between 30+ and 90+ delinquency?",
         "30+ counts loans at least 30 days late and is an early signal; many still cure. 90+ counts loans at least 90 days late, "
         "usually treated as non-performing, and is closer to the final loss."),
        ("What is the difference between delinquency and default?",
         "Delinquency starts with any missed payment. Default is the point at which the lender considers the loan bad, very "
         "often 90 days past due."),
        ("How can delinquency be predicted?",
         "With a credit scoring model at origination and a behavior model during the life of the loan. Both estimate each "
         "customer's probability of falling behind, so the lender can adjust approvals and contact customers early."),
    ],
    MORE=[
        ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay"),
        ("credit-cutoff-optimization.html", "Credit cutoff optimization"),
        ("reject-inference-analysis.html", "Reject inference analysis"),
        ("ai-credit-scoring.html", "AI credit scoring"),
    ],
)


CHURNSW = {'FILE': 'churn-prediction-software.html', 'TITLE': "Churn Prediction Software: How to Choose One (2026 Buyer's Guide)", 'DESC': 'How to choose churn prediction software for banking, insurance and telco: the four types of tools, eight evaluation criteria with what to ask each vendor, how to run a fair proof of concept, and red flags.', 'H1': 'Churn prediction software: how to choose the right one', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 8 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Churn prediction software', 'ABOUT': 'Customer churn prediction software', 'DEF': '<strong>Churn prediction software</strong> learns from customers who left and customers who stayed, gives every current customer a probability of leaving, and helps decide who to contact with a retention offer. The right tool is the one that gets from your data to a retention plan with a measurable return, in a time and a way your team can sustain.', 'SECTIONS': [(None, '<p>This guide is for marketing, retention, analytics and risk teams at banks, insurers, telcos and other subscription businesses that are comparing options. <strong>Transparency:</strong> it is written by Thorcast.AI, one of the vendors.</p>'), ('What churn prediction software should do', '<ul><li><strong>Prepare the data:</strong> join customer, product, usage, billing and service data, and define churn correctly (for example, no activity in 90 days), without leaking future information into the training data.</li><li><strong>Train and compare models</strong> and show their quality on data the model has not seen: AUC, Gini, lift in the top deciles.</li><li><strong>Explain each score:</strong> which signals push a customer toward leaving, so retention teams can act on them.</li><li><strong>Turn the score into a decision:</strong> how many customers to contact, with which offer, and the expected return at every cutoff.</li><li><strong>Score the base regularly and monitor</strong> that the model does not lose accuracy over time.</li></ul>'), ('The four types of tools', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Type</th><th>Strength</th><th>Limit</th></tr></thead><tbody><tr><td>Rules and BI dashboards</td><td>Fast to start; everyone understands them</td><td>They describe who left; they rarely predict who will leave next</td></tr><tr><td>Churn scores built into a CRM or customer data platform</td><td>Already where the marketing team works</td><td>Generic models; little control over the definition of churn, the data or the validation</td></tr><tr><td>General machine learning platforms (AutoML, notebooks)</td><td>Flexible, for any use case</td><td>Need data scientists, and the step from score to retention plan is up to you</td></tr><tr><td>Predictive platforms for a specific industry</td><td>Data preparation, models and decisions in one flow</td><td>Narrower: built for certain industries and decisions</td></tr></tbody></table></div><p>The most common mistake is comparing tools from different families as if they solved the same problem.</p>'), ('Eight criteria, and what to ask each vendor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterion</th><th>What to ask</th><th>Red flag</th></tr></thead><tbody><tr><td>Time to the first useful model</td><td>How long from receiving our data to a validated model?</td><td>Months of setup before seeing a result</td></tr><tr><td>Data preparation</td><td>Who builds the churn definition and the variables, and how is leakage avoided?</td><td>"Just upload a clean table"</td></tr><tr><td>Model quality</td><td>Which out-of-sample metrics do you report, and against which baseline?</td><td>Only accuracy, on the training data</td></tr><tr><td>Explainability</td><td>Can you show why a specific customer has a high score?</td><td>A black box with no reason codes</td></tr><tr><td>From score to action</td><td>Does it calculate how many to contact and the return of the campaign?</td><td>It stops at a list of probabilities</td></tr><tr><td>Scoring and integration</td><td>How is the base scored every month and sent to the CRM or call center?</td><td>A manual export every time</td></tr><tr><td>Monitoring</td><td>How do we know when the model drifts and needs retraining?</td><td>No stability or performance tracking</td></tr><tr><td>Data location and security</td><td>Can sensitive data stay in our infrastructure?</td><td>Data must always go to the vendor\'s cloud</td></tr></tbody></table></div>'), ('How to run a fair proof of concept', '<ol><li>Use the same sample and the same definition of churn for every vendor.</li><li>Keep a time-based holdout: train on older months and test on the most recent ones.</li><li>Compare against what you use today: a rule, a current model or random selection.</li><li>Ask for the lift in the top 10% and 20% of the ranking, not only AUC: that is where the retention budget goes.</li><li>Translate the result into money with your offer cost, contact cost and expected success rate.</li><li>After the proof, plan a live test with a control group that receives no offer.</li></ol>'), ('Red flags', "<ul><li>Results shown only on the vendor's demo data.</li><li>Very high accuracy with no explanation: it often means future information leaked into the model.</li><li>No way to change the definition of churn or the prediction window.</li><li>No control group in the proposal to measure the real effect of retention.</li></ul>"), ('How Thorcast.AI helps', '<p>Thorcast.AI is a predictive analytics platform with AI agents for banking, insurance and telco. For churn, NORA prepares the customer data from plain-language instructions, MJÖ trains and compares models and explains the scores, and the <strong>Churn &amp; attrition</strong> decision layer turns them into a retention plan with the return at every cutoff. Alternative data built in from an address, email or phone can raise predictive power, and sensitive data can stay in your own infrastructure.</p>')], 'FAQ': [('What is churn prediction software?', 'A tool that learns from past customers who left and who stayed, gives every current customer a probability of leaving, and helps decide who to target with retention offers.'), ('Which industries use churn prediction software the most?', 'Banking (account and card attrition), insurance (policy lapses), telco (port-outs and cancellations) and any subscription business.'), ('Is AUC enough to choose a churn model?', 'No. Also look at the lift in the top deciles, where the retention budget is spent, and at the expected return of the campaign at each cutoff.'), ('Do I need a data science team?', 'It depends on the tool. General machine learning platforms usually do. Platforms with AI agents, like Thorcast, let analysts build and validate models by asking in plain language.'), ('How do I measure if churn prediction works?', 'With a live test: contact the customers the model selects and keep a similar control group without an offer. The difference in churn between both groups is the real effect.')], 'MORE': [('what-is-churn.html', 'What is churn? Churn rate formula and calculator'), ('how-to-predict-customer-churn-banking-insurance-telco.html', 'How to predict customer churn in banking, insurance and telco'), ('customer-churn-prediction-model.html', 'Customer churn prediction model'), ('how-to-choose-credit-scoring-software.html', 'How to choose credit scoring software')]}


CREDITDEC = {'FILE': 'credit-decisioning-software.html', 'TITLE': "Credit Decisioning Software: How to Choose One (2026 Buyer's Guide)", 'DESC': 'How to choose credit decisioning software: what it must do, the four types of tools, eight evaluation criteria with what to ask each vendor, how to test it with your own data, and red flags.', 'H1': 'Credit decisioning software: how to choose the right one', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 8 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Credit decisioning software', 'ABOUT': 'Credit decisioning software', 'DEF': '<strong>Credit decisioning software</strong> turns the information about an applicant into a decision: approve, decline, refer for review, and with which limit, price or term. It combines a risk model, the credit policy and a cutoff, and should show the economic impact of that policy before it goes live.', 'SECTIONS': [(None, '<p>This guide is for risk, credit and analytics teams at banks, lenders, fintechs, retail finance companies, insurers and telcos. <strong>Transparency:</strong> it is written by Thorcast.AI, one of the vendors.</p>'), ('What credit decisioning software must do', '<ul><li><strong>Gather the data</strong> of each application: internal history, bureau data and, where it helps, alternative data.</li><li><strong>Estimate the risk</strong> with a calibrated model, so a probability of default of 5% really means about 5 bad loans in 100.</li><li><strong>Apply the policy:</strong> eligibility rules, exclusions and limits by segment.</li><li><strong>Set the cutoff</strong> where the expected profit, the approval rate and the risk appetite are balanced.</li><li><strong>Explain each decision</strong>, especially declines, and keep a record for audit and the regulator.</li><li><strong>Monitor</strong> approvals, bad rates and model stability, and allow a champion–challenger test before replacing a model.</li></ul>'), ('The four types of tools', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Type</th><th>Strength</th><th>Limit</th></tr></thead><tbody><tr><td>Business rules engines</td><td>Fast, flexible rules that the business can change</td><td>The quality of the decision depends on a model that someone else has to build</td></tr><tr><td>Decisioning offered by credit bureaus</td><td>Data and a generic score already included</td><td>Generic models; little room to use your own data and history</td></tr><tr><td>Loan origination systems with a decision module</td><td>Workflow, documents and decision in one system</td><td>The analytical part is often basic, and changing a model can take a long project</td></tr><tr><td>Predictive platforms with decision layers</td><td>Models built on your data and their economic impact at every cutoff</td><td>Need to connect to the system that runs your origination workflow</td></tr></tbody></table></div><p>Many lenders combine two of them: a platform that builds the model and sets the policy, and an origination system or rules engine that executes it at the point of sale.</p>'), ('Eight criteria, and what to ask each vendor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterion</th><th>What to ask</th><th>Red flag</th></tr></thead><tbody><tr><td>Model quality</td><td>Which out-of-sample metrics do you report against our current score?</td><td>Only results on the vendor\'s demo data</td></tr><tr><td>Use of our own data</td><td>Can the model learn from our history, including rejected applicants?</td><td>One generic score for every lender</td></tr><tr><td>Calibration</td><td>Do the predicted probabilities match the observed bad rates by band?</td><td>Only a ranking, with no calibrated probabilities</td></tr><tr><td>From score to policy</td><td>Does it show approval, bad rate and profit at every cutoff?</td><td>The cutoff is set by intuition or by a fixed rule</td></tr><tr><td>Explainability</td><td>Can you show the main reasons for each decline?</td><td>A black box with no reason codes</td></tr><tr><td>Speed of change</td><td>How long does it take to update a model or a rule?</td><td>A new project for every change</td></tr><tr><td>Testing and monitoring</td><td>Can we run a champion–challenger test and track stability?</td><td>No way to compare a new model in production</td></tr><tr><td>Data location and security</td><td>Can sensitive data stay in our infrastructure?</td><td>Data must always go to the vendor\'s cloud</td></tr></tbody></table></div>'), ('How to test it with your own data', '<ol><li>Pick a recent sample of applications with known outcomes, including declined applicants where possible.</li><li>Ask every vendor to work on the same sample and the same definition of default.</li><li>Compare against your current score on a time-based holdout, not only on the training data.</li><li>Enter the economics of your product (margin on a repaid loan, loss on a defaulted one) and compare profit at the same risk.</li><li>Check the explanations of a few real declines with the team that talks to customers.</li><li>Before replacing the model, run it in parallel as a challenger and compare decisions.</li></ol>'), ('Red flags', '<ul><li>The vendor talks about approval rates but never about the bad rate at the same approval rate.</li><li>The model is trained only on approved loans and nobody mentions <a href="reject-inference-analysis.html">reject inference</a>.</li><li>No calibration check: probabilities that do not match reality lead to wrong cutoffs.</li><li>Every change to a model or a rule needs a new contract or a long project.</li></ul>'), ('How Thorcast.AI helps', '<p>Thorcast.AI is a predictive analytics platform with AI agents. NORA prepares the data, MJÖ trains and compares scoring models against your current one, and the <strong>decision layers</strong> show approval, bad rate and profit at every cutoff. Use the preconfigured <strong>Thorcast Decision Layers</strong>, or describe your own rule to MJÖ and get a <strong>Customized Decision Layer</strong> that you review and approve. Alternative data can raise predictive power for applicants with little history, and sensitive data can stay in your own infrastructure. See how to set the cutoff in our <a href="credit-cutoff-optimization.html">credit cutoff guide</a>.</p>')], 'FAQ': [('What is credit decisioning software?', 'Software that turns the data of each credit application into a decision (approve, decline or refer) and its terms, by combining a risk model, the credit policy and a cutoff.'), ('What is the difference between credit scoring and credit decisioning?', 'Scoring estimates the risk of each applicant. Decisioning uses that score, together with the policy and the economics of the product, to decide whom to approve and on what terms.'), ('Is a rules engine enough?', 'A rules engine executes decisions well, but the quality of the decision depends on the model and the cutoff behind it. Most lenders need both: a good model and a way to apply it.'), ('How do I choose the cutoff?', 'Use the economics of the product: the margin on a loan that is repaid and the loss on one that defaults. The profitable cutoff is where the expected profit is highest within your risk appetite.'), ('How long does it take to change a credit model?', 'With traditional tools it is usually a project of weeks or months. With Thorcast, a challenger model can be trained and compared with your current score in hours.')], 'MORE': [('credit-cutoff-optimization.html', 'Credit cutoff optimization and calculator'), ('how-to-choose-credit-scoring-software.html', 'How to choose credit scoring software'), ('reject-inference-analysis.html', 'Reject inference analysis'), ('what-is-loan-delinquency.html', 'What is loan delinquency?')]}


AUTOML = {'FILE': 'automl-platform.html', 'TITLE': 'AutoML Platform for Banking, Insurance and Telco: What to Look For (2026)', 'DESC': 'What an AutoML platform does, what banks, insurers and telcos need beyond accuracy, eight evaluation criteria, the main use cases and how AutoML with AI agents takes you from data to business decisions.', 'H1': 'AutoML platform for banking, insurance and telco: what to look for', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 8 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'AutoML platform', 'ABOUT': 'Automated machine learning (AutoML) platforms', 'DEF': 'An <strong>AutoML platform</strong> (automated machine learning) automates the repetitive steps of building a predictive model: preparing variables, trying many algorithms, tuning them and comparing results. In banking, insurance and telco, the best platforms also explain each prediction, check calibration and turn the model into a business decision.', 'SECTIONS': [(None, '<p>Building a predictive model by hand takes weeks: cleaning data, creating variables, testing algorithms and validating results. AutoML does much of that work automatically, so analysts and data scientists can spend their time on the business question. This guide explains what to look for when the models will decide credit, retention or fraud.</p>'), ('What an AutoML platform does', '<ul><li><strong>Data preparation:</strong> joins tables, handles missing values and creates candidate variables.</li><li><strong>Model search:</strong> trains many algorithms (gradient boosting, logistic regression, neural networks and others) and tunes them.</li><li><strong>Validation:</strong> compares models on data they have not seen and ranks them by the metric that matters.</li><li><strong>Explanation:</strong> shows which variables drive each prediction.</li><li><strong>Deployment and monitoring:</strong> scores new data and tracks whether the model keeps its accuracy.</li></ul>'), ('What banking, insurance and telco need beyond accuracy', "<p>In these industries a model is not finished when it ranks well. It must also:</p><ul><li><strong>Avoid leakage:</strong> no variable may use information that would not be available at decision time.</li><li><strong>Be calibrated:</strong> a predicted probability of 10% should mean about 10 events in 100.</li><li><strong>Be explainable:</strong> credit declines and pricing decisions need clear reasons for customers and regulators.</li><li><strong>Translate into money:</strong> the useful question is how many customers to approve, contact or block, and what that is worth.</li><li><strong>Respect where the data lives:</strong> sensitive data can stay in the company's own infrastructure.</li></ul>"), ('Main use cases', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Use case</th><th>What the model predicts</th><th>Decision it supports</th></tr></thead><tbody><tr><td><a href="ai-credit-scoring.html">Credit scoring</a></td><td>Probability of default</td><td>Approve, decline and set the <a href="credit-cutoff-optimization.html">cutoff</a></td></tr><tr><td><a href="what-is-churn.html">Churn</a></td><td>Probability of leaving</td><td>Who receives a retention offer</td></tr><tr><td><a href="collections-model-propensity-to-pay.html">Collections</a></td><td>Propensity to pay</td><td>Who to contact first and with which offer</td></tr><tr><td><a href="fraud-detection-machine-learning.html">Fraud</a></td><td>Probability that a transaction or application is fraudulent</td><td>Approve, review or block</td></tr><tr><td>Cross-sell and customer value</td><td>Propensity to buy, expected value</td><td>Which product to offer to whom</td></tr></tbody></table></div>'), ('Eight criteria to evaluate an AutoML platform', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterion</th><th>What to ask</th></tr></thead><tbody><tr><td>Time to the first useful model</td><td>How long from our data to a validated model?</td></tr><tr><td>Data preparation</td><td>Does it build variables and detect leakage, or does it expect a clean table?</td></tr><tr><td>Model quality</td><td>Which out-of-sample metrics does it report, against which baseline?</td></tr><tr><td>Calibration</td><td>Does it check that probabilities match observed rates?</td></tr><tr><td>Explainability</td><td>Can it explain an individual prediction in plain language?</td></tr><tr><td>From model to decision</td><td>Does it show the business impact at every cutoff?</td></tr><tr><td>Who can use it</td><td>Can business analysts work with it, or only data scientists?</td></tr><tr><td>Data location and security</td><td>Can sensitive data stay in our infrastructure?</td></tr></tbody></table></div>'), ('AutoML with AI agents', '<p>Classic AutoML automates model training. AutoML with AI agents goes further: the user describes the goal in plain language, and the agents prepare the data, train and compare models, explain them and propose the decision. The team reviews each step and approves it, so speed does not come at the cost of control.</p>'), ('How Thorcast.AI helps', '<p>Thorcast.AI is a predictive analytics platform with AI agents for banking, insurance and telco. <strong>NORA</strong> prepares and enriches the data from plain-language instructions, <strong>MJÖ</strong> trains, compares and explains the models, and the <strong>decision layers</strong> turn each score into a business decision with its economic impact. Proprietary alternative data, built from an address, email or phone, can lift predictive power without integrating a new provider. A new model takes hours rather than months, and sensitive data can stay in your own infrastructure.</p>')], 'FAQ': [('What is an AutoML platform?', 'Software that automates the repetitive steps of building a machine learning model: preparing variables, training and tuning many algorithms, and comparing them on data they have not seen.'), ('Does AutoML replace data scientists?', 'No. It removes repetitive work so data scientists and analysts can focus on the business question, the data and the validation. People still review and approve each model.'), ('Is AutoML suitable for regulated industries like banking and insurance?', 'Yes, when the platform explains each prediction, checks calibration, avoids leakage and keeps a record of how each model was built and validated.'), ('What is the difference between AutoML and AutoML with AI agents?', 'Classic AutoML automates training. With AI agents, the user describes the goal in plain language and the agents also prepare the data, explain the models and propose the business decision.'), ('How long does it take to build a model with AutoML?', 'It depends on the data and the platform. With Thorcast, a validated model and its decision layer take hours.')], 'MORE': [('credit-decisioning-software.html', 'Credit decisioning software: how to choose one'), ('churn-prediction-software.html', 'Churn prediction software: how to choose one'), ('how-to-choose-credit-scoring-software.html', 'How to choose credit scoring software'), ('thorcast-vs-datarobot.html', 'Thorcast.AI vs DataRobot')]}

CHAMPGUIDE = {'FILE': 'how-to-run-a-champion-challenger-test.html', 'TITLE': 'How to Run a Champion–Challenger Test for Credit Models (Step by Step)', 'DESC': 'Step-by-step guide to a champion–challenger test for credit and risk models: the comparison dataset, Gini and KS, the same operating point, the swap set and the economic impact, with a worked example.', 'H1': 'How to run a champion–challenger test for credit models', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 9 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Champion–challenger test', 'ABOUT': 'Champion–challenger testing of credit risk models', 'VIDEO': {'src': 'assets/tutorials/5-campeon-desafiante.en.mp4', 'poster': 'assets/tutorials/5-campeon-desafiante-cover.jpg', 'name': 'Champion–Challenger: challenge your best model', 'cap': 'Tutorial: compare a challenger with your current model and measure the economic impact in Thorcast.AI.'}, 'DEF': 'A <strong>champion–challenger test</strong> compares the model you use today (the champion) with a new one (the challenger) on the same customers, the same period and the same definition of bad, and replaces the champion only when the challenger produces a better business result at the cutoff you will actually use.', 'SECTIONS': [('When to run one', '<ul><li>You trained a new model, or a vendor offers one.</li><li>You want to know what a new data source, such as alternative data, adds to your current score.</li><li>Monitoring shows drift (a rising PSI) or a drop in Gini or KS.</li><li>The product, the channel or the credit policy changed.</li></ul>'), ('Step 1. Write down the question and the decision rule', '<p>Before looking at any result, agree on what would make you switch: for example, <em>"replace the champion if, at 70% approval, the challenger lowers the bad rate by at least half a point and raises net profit"</em>. Fixing the rule first keeps the test honest and makes the committee discussion short.</p>'), ('Step 2. Build the comparison dataset', '<p>One row per application, with:</p><ul><li>a record ID;</li><li>the observed outcome (good or bad) once it has matured;</li><li>the champion score and the challenger score for that same record;</li><li>the direction of each score: whether a higher value means more or less risk.</li></ul><p>Both scores must cover the same population and period. If the challenger uses new data, enrich the records as they were at the moment of the decision, not today.</p>'), ('Step 3. Compare ranking power', '<p>Start with the usual metrics on the same records: <strong>AUC, Gini and KS</strong>, plus the event rate. Then split each score into bands (quintiles, deciles or vigintiles) and compare the bad rate band by band. A good challenger shows a steeper slope: fewer bads in the best bands and more in the worst.</p>'), ('Step 4. Compare at the same operating point', '<p>Two scores on different scales cannot share a numeric cutoff. Compare them at the same share of the population instead, for example approving the best 70% according to each model. Then look at the <strong>swap set</strong>: who one model approves and the other declines.</p><p><strong>Worked example (illustrative figures):</strong> 10,000 applicants, 1,000 of them bad; both models approve 7,000.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Group</th><th>Applicants</th><th>Bads</th><th>Bad rate</th></tr></thead><tbody><tr><td>Approved by both</td><td>6,100</td><td>342</td><td>5.6%</td></tr><tr><td>Approved only by the champion</td><td>900</td><td>118</td><td>13.1%</td></tr><tr><td>Approved only by the challenger</td><td>900</td><td>38</td><td>4.2%</td></tr><tr><td><strong>Champion: total approved</strong></td><td>7,000</td><td>460</td><td>6.6%</td></tr><tr><td><strong>Challenger: total approved</strong></td><td>7,000</td><td>380</td><td>5.4%</td></tr></tbody></table></div><p>Both models agree on most applicants. The whole difference sits in the 900 they swap: the challenger declines a group with a 13.1% bad rate and approves instead one with 4.2%.</p>'), ('Step 5. Translate the difference into money', '<p>Metrics persuade analysts; money persuades the committee. Assume, as an illustration, a margin of 300 per good loan and a loss of 2,000 per bad loan:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Champion</th><th>Challenger</th></tr></thead><tbody><tr><td>Good loans approved</td><td>6,540</td><td>6,620</td></tr><tr><td>Bad loans approved</td><td>460</td><td>380</td></tr><tr><td>Margin from goods</td><td>1,962,000</td><td>1,986,000</td></tr><tr><td>Losses from bads</td><td>−920,000</td><td>−760,000</td></tr><tr><td><strong>Net result</strong></td><td><strong>1,042,000</strong></td><td><strong>1,226,000</strong></td></tr></tbody></table></div><p>At the same approval rate the challenger adds 184,000 per 10,000 applicants. Repeat the calculation across several cutoffs: a challenger can also be used to approve more customers at the same bad rate.</p>'), ('Step 6. Decide, roll out and keep the evidence', '<ol><li>Apply the rule you wrote in step 1.</li><li>If you need proof in real conditions, run a live split: send 10% to 20% of new applicants to the challenger and the rest to the champion.</li><li>Deploy the winner and monitor PSI and performance from the first month.</li><li>Keep the comparison report: it is the evidence validators, auditors and the regulator will ask for.</li></ol>'), ('Good practice', '<ul><li>Use the same population, period and definition of bad for both models.</li><li>Let the outcome mature before comparing: 30+ days past due gives an earlier signal than 90+.</li><li>Compare at the cutoff you will really use, not only on overall Gini.</li><li>Include the economic impact and, when relevant, how many manual reviews each model needs.</li></ul>'), ('How Thorcast.AI helps', '<ul><li><strong>Champion–Challenger</strong> takes one file with a record ID, the observed target and one score column per model, so either model can come from outside Thorcast, such as your current scorecard or a bureau score.</li><li>A compatibility check confirms both scores describe the same population and flags duplicates, missing values or a target that is not binary.</li><li>It compares AUC, Gini and KS, the scorecard of each model by quintiles, deciles or vigintiles, and a differential scorecard band by band.</li><li>At an operating point (the top X% by risk) it shows both confusion matrices and the marginal change, with a verdict on which model classifies better.</li><li>The Decision Layer sheet computes the economic result of both models with the same inputs, for lump-sum and amortizing loans, fraud, collections, churn, lead qualification, propensity and cross-sell, with the economic winner at the cutoff and a cutoff sweep.</li></ul>')], 'FAQ': [('What is the difference between a champion–challenger test and an A/B test?', 'They are the same idea applied to decision models. A champion–challenger test can also be run offline on historical data, comparing both scores on the same past applicants, before any customer is affected.'), ('What share of traffic should the challenger get in a live test?', 'Usually 10% to 20%: enough to measure the result with confidence, small enough to limit the risk if the challenger underperforms.'), ('Can I compare models trained on different data?', 'Yes. What must match is the population, the period and the outcome. Each model can use its own variables; that is exactly how you measure what new data adds.'), ('Why compare at the same approval rate instead of the same score?', 'Because two models rarely share a scale. Fixing the share of approved applicants puts both on the same footing and shows the trade-off the business will actually face.'), ('How long does a champion–challenger test take?', 'An offline comparison on historical data takes hours. A live test needs the outcome to mature, which for credit usually means several months of originations.')], 'MORE': [('champion-challenger.html', 'Champion–challenger: definition (glossary)'), ('credit-cutoff-optimization.html', 'Credit cutoff optimization'), ('population-stability-index.html', 'Population Stability Index (PSI)'), ('reject-inference-analysis.html', 'Reject inference analysis'), ('alternative-data-credit-scoring.html', 'Alternative data credit scoring'), ('tutorials.html', 'Video tutorials')]}

THINFILE = {'FILE': 'thin-file-credit-scoring.html', 'TITLE': 'Thin-File Credit Scoring: How to Score Customers With No Credit History', 'DESC': 'How to score thin-file and new-to-credit applicants with alternative data: segments, a step-by-step method, published Gini results by bureau depth, a worked example and good practice.', 'H1': 'Thin-file credit scoring: how to score customers with little or no credit history', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 9 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Thin-file credit scoring', 'ABOUT': 'Credit scoring for thin-file and new-to-credit customers', 'VIDEO': {'src': 'assets/use-cases/banking/01-originacion-credito.en.mp4', 'poster': 'assets/use-cases/banking/01-originacion-credito-cover.en.jpg', 'name': 'AI credit scoring: approve more loans at the same risk', 'cap': 'Use case video: credit origination with alternative data. Illustrative example.'}, 'DEF': 'A <strong>thin-file</strong> applicant has too little credit history at the bureau for a traditional score to rank them well: young adults, recent immigrants, informal workers or people who have always paid in cash. <strong>Thin-file credit scoring</strong> adds other evidence, such as alternative data, so lenders can approve good customers in this group at a controlled risk.', 'SECTIONS': [('Three segments, three strategies', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segment</th><th>What the bureau shows</th><th>Where the evidence comes from</th></tr></thead><tbody><tr><td>Bureau hit</td><td>Several products and a long history</td><td>The bureau, enriched with internal and alternative data</td></tr><tr><td>Thin file</td><td>One or two products, or a short history</td><td>A mix: what the bureau has, plus alternative data</td></tr><tr><td>No hit</td><td>Nothing</td><td>Alternative data, the application and any relationship with the lender</td></tr></tbody></table></div><p>Treating the three groups the same way is the most common reason thin-file applicants are declined by default. Identify the segment first, then decide which data and which model will rank each one.</p>'), ('What data helps', '<ul><li><strong>Contact data quality:</strong> whether the email and phone are valid, how old they are and the carrier.</li><li><strong>Digital footprint:</strong> which types of platforms an email or phone is linked to.</li><li><strong>Location:</strong> the profile of the area around the applicant\'s address.</li><li><strong>Relationship and payments:</strong> accounts, deposits or bill payments the customer shares or already has with you.</li></ul><p>More on each family in <a href="alternative-data-credit-scoring.html">alternative data credit scoring</a>.</p>'), ('Step-by-step method', '<ol><li><strong>Segment</strong> applicants by bureau depth: hit, thin file and no hit.</li><li><strong>Build the sample</strong> with the outcome of approved loans and, where possible, a <a href="reject-inference-analysis.html">reject inference</a> for declined applicants, because thin-file customers are over-represented among them.</li><li><strong>Enrich at the moment of the decision:</strong> add the alternative data as it was when each application arrived, not as it is today.</li><li><strong>Train</strong> one model with segment indicators, or a dedicated model for thin file and no hit when there is enough volume.</li><li><strong>Validate by segment:</strong> Gini and KS overall and, above all, inside the thin-file and no-hit groups.</li><li><strong>Set the cutoff per segment</strong> with the economics of the product, and start with smaller limits that grow as the customer pays.</li><li><strong>Monitor and challenge:</strong> track PSI and the bad rate by segment, and compare new models with a <a href="how-to-run-a-champion-challenger-test.html">champion–challenger test</a>.</li></ol>'), ('What results to expect', '<p>Across 68 models in 12 countries, adding alternative data raised the institution\'s own Gini by a median of 35%. The less history customers have, the larger the gain:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segment</th><th>Median Gini uplift</th></tr></thead><tbody><tr><td>Bureau hit</td><td>+11%</td></tr><tr><td>Thin file</td><td>+32%</td></tr><tr><td>No bureau history</td><td>+36%</td></tr></tbody></table></div><p>On their own, without bureau data, Core and Deep Signals reach a Gini of 0.31 for customers with little or no history. These figures come from the founding team\'s experience in banking, consumer finance and telco (<a href="faq.html#gini-uplift">results by country</a>); a proof of concept measures the uplift on your own portfolio.</p>'), ('Worked example (illustrative figures)', '<p>A lender receives 20,000 applications a month; 6,000 are thin file or no hit. With the current bureau-based policy it approves 20% of them, 1,200 applicants, with a 9% bad rate.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Current policy</th><th>Model with alternative data</th></tr></thead><tbody><tr><td>Thin-file applicants</td><td>6,000</td><td>6,000</td></tr><tr><td>Approved</td><td>1,200 (20%)</td><td>2,700 (45%)</td></tr><tr><td>Bad rate of the approved</td><td>9%</td><td>9%</td></tr><tr><td>Extra loans per month</td><td>—</td><td>+1,500</td></tr></tbody></table></div><p>Because the new model ranks this group better, the lender can approve more than twice as many thin-file applicants with the same bad rate. Starting with lower limits and raising them as customers pay keeps the risk of the first months under control.</p>'), ('Good practice', '<ul><li>Use data obtained lawfully and with the consent your market requires.</li><li>Check fairness: the model must not act as a proxy for protected characteristics.</li><li>Keep every variable explainable, so a decline can be justified to the customer and the regulator.</li><li>Report results by segment: an overall Gini can hide how the model behaves for thin-file applicants.</li><li>Plan the graduation path: once a thin-file customer builds history, their behavior becomes your best data.</li></ul>'), ('How Thorcast.AI helps', '<ul><li>Every record already has a key (an email, a phone, an address) and the Data Enrichment Network turns it into model-ready signals: more than 3,000 data points condensed into 261 signals, with Core Signals, Deep Signals, Geo Intelligence and Credit Bureau families.</li><li>NORA prepares the data and MJÖ trains and compares the models, explains each variable in plain language and generates audit-ready reports.</li><li>Decision layers show approval, risk and economic impact for every cutoff, and Champion–Challenger compares the new model with your current score.</li><li>In a proof of concept you enrich a sample, train a challenger and measure in about an hour how much your score improves; data preparation, training and scoring can run on your own infrastructure, so sensitive data can stay there.</li></ul>')], 'FAQ': [('What is a thin-file customer?', 'An applicant with little credit history at the bureau, typically one or two products or a short history, so traditional scores cannot rank them reliably.'), ('What is the difference between thin file and no hit?', 'A thin-file applicant has some bureau history, but too little. A no-hit applicant has none at all. Both benefit from alternative data, and no-hit applicants depend on it the most.'), ('Can you build a credit score with no bureau data at all?', 'Yes. Alternative data on its own can rank risk: in our experience, Core and Deep Signals reach a Gini of 0.31 for customers with little or no history, before adding any internal data.'), ('Is scoring thin-file customers riskier?', 'Not when the model ranks them well and the policy is set with care. Setting the cutoff per segment and starting with smaller limits lets lenders grow approvals without raising the bad rate.'), ('How do I know if alternative data works for my portfolio?', 'Run a proof of concept: enrich a sample of past applications, train a challenger and compare it with your current score, especially inside the thin-file segment.')], 'MORE': [('alternative-data-credit-scoring.html', 'Alternative data credit scoring (glossary)'), ('reject-inference-analysis.html', 'Reject inference analysis'), ('how-to-run-a-champion-challenger-test.html', 'How to run a champion–challenger test'), ('credit-cutoff-optimization.html', 'Credit cutoff optimization'), ('ai-credit-scoring.html', 'AI credit scoring with alternative data'), ('faq.html#gini-uplift', 'Gini uplift results by country')]}

OPSTELCO = {'FILE': 'telco-predictive-maintenance-field-service.html', 'TITLE': 'Predictive Maintenance in Telco: Prevent Faults and Failed Technician Visits', 'DESC': 'How telcos use AI to fix service faults before customers complain and to avoid failed technician visits: what each model predicts, worked examples with Gini and net savings, and how to decide how many interventions to make.', 'H1': 'Predictive maintenance in telco: prevent faults and failed technician visits', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 7 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Telco predictive maintenance', 'ABOUT': 'Predictive maintenance and field service optimization in telecommunications', 'VIDEO': {'src': 'assets/use-cases/telco/03-fallas-servicio.en.mp4', 'poster': 'assets/use-cases/telco/03-fallas-servicio-cover.en.webp', 'name': 'Telco: anticipate service faults before the complaint', 'cap': 'Use case video: prevent faults and complaints in fixed broadband. Example from the video.'}, 'DEF': '<strong>Predictive maintenance in telco</strong> uses data from the network, the equipment and past tickets to predict which customers will suffer a fault soon, so the operator can fix it before the customer calls. The same approach predicts which technician visits will fail because nobody is home, so they can be confirmed or rescheduled first.', 'SECTIONS': [(None, '<p>Every complaint and every wasted truck roll has a cost: call center time, technicians, credits to the customer and, over time, churn. Both problems can be anticipated with data the operator already has.</p>'), ('Two models, two decisions', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Model</th><th>What it predicts</th><th>Action</th></tr></thead><tbody><tr><td>Fault prevention</td><td>Which lines or customers will have a service fault and complain</td><td>Preventive intervention before the call</td></tr><tr><td>Failed visit</td><td>Which scheduled visits will find the customer absent</td><td>Confirm, reschedule or reassign the visit first</td></tr></tbody></table></div>'), ('Example 1: anticipate faults before the complaint', '<p>In the example from the video, a Thorcast model raises the Gini from 0.46 to 0.63. With the same number of preventive interventions, that means <strong>6,300 fewer complaints</strong> and <strong>US$ 319,000 of net savings a year</strong>.</p>'), ('Example 2: avoid failed technician visits', '<p>Here the model predicts that the customer will not be home. The Gini rises from 0.38 to 0.50, and with the same 60,000 confirmation calls there are <strong>2,100 fewer failed visits</strong> and <strong>US$ 143,000 of net savings a year</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/02-visita-fallida-cover.en.webp" src="assets/use-cases/telco/02-visita-fallida.en.mp4" aria-label="Telco: predict failed technician visits" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Use case video: predict failed technician visits. Example from the video.</figcaption></figure>'), ('How many interventions to make', '<p>Rank customers by risk and act from the top while the expected saving per action, risk × cost avoided, is higher than the cost of acting. Field capacity and the call center set the practical limit; the model tells you who to put inside it.</p>'), ('How Thorcast.AI helps', "<ul><li>NORA prepares and joins network, equipment, ticket and customer data from plain-language instructions.</li><li>MJÖ trains and compares several algorithms and explains which signals drive each prediction.</li><li>Describe your cost rule to MJÖ and get a Customized Decision Layer that shows savings and capacity at every cutoff.</li><li>Champion–Challenger compares the model with today's rule, and scoring can run on your own infrastructure.</li></ul>")], 'FAQ': [('What data does a fault prediction model use?', "Network and equipment signals, past faults and tickets, the age and type of the equipment, and the customer's history. Weather or location can add context."), ('How is a failed visit prediction used?', 'The riskiest visits are confirmed first, rescheduled or given a time window the customer accepts, so technicians stop driving to empty homes.'), ('How do we measure the result?', 'Compare complaints and failed visits between the group managed with the model and a similar control group, at the same number of interventions.'), ('Does it only work for fixed broadband?', 'No. The same approach applies to mobile networks, pay TV, utilities and any business with field service.')], 'MORE': [('propensity-model.html', 'Propensity model'), ('confusion-matrix.html', 'Confusion matrix'), ('lift-chart.html', 'Lift and cumulative gains'), ('customer-churn-prediction-model.html', 'Customer churn prediction model'), ('tutorials.html', 'Video tutorials')]}

CROSSSELL = {'FILE': 'cross-sell-model.html', 'TITLE': 'Cross-Sell Model: Who to Offer the Next Product (Banking, Insurance, Telco)', 'DESC': 'How to build a cross-sell model that finds who will buy because of the offer, not who would buy anyway: incremental sales, examples from banking, telco, insurance and brokers, and how many customers to contact.', 'H1': 'Cross-sell model: who to offer the next product', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated November 30, 2026 · 8 min read', 'MODIFIED': '2026-11-30', 'CRUMB': 'Cross-sell model', 'ABOUT': 'Cross-sell and next best offer models', 'VIDEO': {'src': 'assets/use-cases/banking/04-venta-cruzada-activacion.en.mp4', 'poster': 'assets/use-cases/banking/04-venta-cruzada-activacion-cover.en.jpg', 'name': 'AI cross-sell: who to offer the next product', 'cap': 'Use case video: cross-sell and activation in banking. Illustrative example.'}, 'DEF': 'A <strong>cross-sell model</strong> ranks current customers by how likely they are to buy an additional product when they receive an offer, so the same commercial capacity produces more sales and more customer value. The best models aim at the sales the offer <em>causes</em>, not at customers who would have bought anyway.', 'SECTIONS': [('Responding is not buying, and buying is not always caused by the offer', '<p>A classic response model finds customers likely to buy. Some of them would have bought without any offer, so contacting them adds cost but no sale. An incremental view looks at four groups:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Group</th><th>Without offer</th><th>With offer</th><th>Worth contacting?</th></tr></thead><tbody><tr><td>Persuadable</td><td>Does not buy</td><td>Buys</td><td>Yes: this is the real gain</td></tr><tr><td>Sure thing</td><td>Buys</td><td>Buys</td><td>No: the sale happens anyway</td></tr><tr><td>Lost cause</td><td>Does not buy</td><td>Does not buy</td><td>No</td></tr><tr><td>Do not disturb</td><td>Buys or stays</td><td>Reacts badly</td><td>No</td></tr></tbody></table></div><p>Measuring this needs a control group that does not receive the offer.</p>'), ('Banking: more sales caused with the same contacts', '<p>In the illustrative example from the video, with the same contacts the campaign causes <strong>210 sales per quarter with Thorcast versus 120 with the current model</strong>, about <strong>US$ 101,700 a year</strong>.</p>'), ('Other industries', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Industry</th><th>Example from the video</th></tr></thead><tbody><tr><td>Telco: next best offer</td><td>Gini from 0.42 to 0.56; with the same 187,500 offers, 1,350 more plan upgrades</td></tr><tr><td>Life and health insurance</td><td>Simulated example with 400 offers: 27 purchases with the current list, 36 with Thorcast on internal data and 39 with enriched data</td></tr><tr><td>Insurance brokers</td><td>With the same 240,000 contacts, the current model finds 21,000 of the 48,000 customers who buy a second policy; Thorcast finds 25,000</td></tr></tbody></table></div><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/04-siguiente-oferta-cover.en.webp" src="assets/use-cases/telco/04-siguiente-oferta.en.mp4" aria-label="Next best offer in telco" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Use case video: next best offer in telco. Example from the video.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/05-venta-cruzada-cover.en.webp" src="assets/use-cases/insurance/05-venta-cruzada.en.mp4" aria-label="Cross-sell in insurance" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Use case video: cross-sell in life and health insurance. Simulated example.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud-cover.en.webp" src="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud.en.mp4" aria-label="Insurance brokers: life and health cross-sell" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Use case video: life and health cross-sell for brokers. Example from the video.</figcaption></figure>'), ('How many customers to contact', '<p>Contact customers in order of score while the expected value of one more contact, probability × margin per sale − contact cost, is positive, and within the capacity of the team or channel. See the <a href="propensity-model.html">propensity model</a> entry for a worked example.</p>'), ('How Thorcast.AI helps', '<ul><li>MJÖ builds and compares cross-sell and propensity models and explains the signals behind each score.</li><li>The Cross sell and Propensity to buy decision layers use your margin per conversion, cost per targeted customer and annual audience to show the return at every cutoff and the optimal one, by 5, 10 or 20 score bands.</li><li>Alternative data from an email, phone or address adds signals, as in the insurance example where enriched data raised purchases from 36 to 39.</li><li>Champion–Challenger compares the new model with your current list before the campaign.</li></ul>')], 'FAQ': [('What is the difference between cross-sell and upsell?', 'Cross-sell offers a different product; upsell offers a better version of the one the customer has, such as a higher plan. The same models serve both.'), ('What is a next best offer model?', 'A model, or a set of models, that chooses which product to offer each customer, usually the one with the highest expected value.'), ('How do I measure a cross-sell campaign?', 'Against a control group that receives no offer: the difference in purchases is the incremental effect.'), ('Do I need a lot of data?', "You need past offers or purchases and the customer's history. Enrichment helps when internal history is thin.")], 'MORE': [('propensity-model.html', 'Propensity model'), ('customer-lifetime-value-cltv.html', 'Customer lifetime value (CLTV)'), ('lift-chart.html', 'Lift and cumulative gains'), ('churn-prediction-software.html', 'Churn prediction software'), ('tutorials.html', 'Video tutorials')]}

PRICING = {'FILE': 'insurance-pricing-claims-cost-model.html', 'TITLE': 'Insurance Pricing with AI: Predict Claims Cost per Policy (Pure Premium)', 'DESC': 'How insurers use machine learning to predict the expected claims cost of each policy or quote: frequency, severity and pure premium, worked examples in auto and health insurance, and how to go from the pure premium to a technical price.', 'H1': 'Insurance pricing with AI: predict the claims cost of each policy', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated December 1, 2026 · 7 min read', 'MODIFIED': '2026-12-01', 'CRUMB': 'Insurance pricing and claims cost', 'ABOUT': 'Insurance pricing, pure premium and claims cost forecasting', 'VIDEO': {'src': 'assets/use-cases/general-insurance/01-pricing-automotriz.en.mp4', 'poster': 'assets/use-cases/general-insurance/01-pricing-automotriz-cover.en.webp', 'name': 'Auto insurance pricing with AI: claims cost per quote', 'cap': 'Use case video: auto insurance pricing. Example from the video, on a test portfolio.'}, 'DEF': 'An <strong>insurance pricing model</strong> predicts the expected annual claims cost of each policy or quote, known as the <strong>pure premium</strong> or <strong>loss cost</strong>. The insurer then adds expenses, commissions and margin to reach the technical price. The more accurately the pure premium separates good risks from bad ones, the less one group subsidizes the other.', 'SECTIONS': [(None, '<p>Two drivers with the same tariff do not always carry the same risk. When the tariff cannot tell them apart, the insurer overcharges good risks, who leave for a competitor, and undercharges bad ones, who stay. Machine learning finds the difference in data the insurer already has.</p>'), ('Frequency, severity and pure premium', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Concept</th><th>What it measures</th><th>Formula</th></tr></thead><tbody><tr><td>Frequency</td><td>How often claims happen</td><td>Number of claims ÷ exposure</td></tr><tr><td>Severity</td><td>How much each claim costs</td><td>Claims cost ÷ number of claims</td></tr><tr><td>Pure premium (loss cost)</td><td>Expected claims cost per unit of exposure</td><td>Frequency × severity = claims cost ÷ exposure</td></tr></tbody></table></div><p><strong>Exposure</strong> is the time each policy was in force, usually in years or months. A policy covered for three months must count less than one covered for twelve. Most policies have no claim in a year, so the target is mostly zeros with a few large values; a <strong>Tweedie</strong> objective models that shape directly.</p>'), ('Example 1: auto insurance pricing', '<p>In the example from the video, on a test portfolio, the error of the expected claims cost per quote drops <strong>from 4.5% to 2%</strong> with a Thorcast model, and <strong>to 1%</strong> with enriched data. The final price is always decided by the insurer.</p>'), ('Example 2: health insurance claims forecast', '<p>The same approach forecasts the claims of a health portfolio before renewal. In a simulated example, the current forecast misses by <strong>2.6%</strong>; Thorcast lowers the error to <strong>1.4% with internal data</strong> and to <strong>0.8% with enriched data</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/02-siniestralidad-salud-cover.en.webp" src="assets/use-cases/insurance/02-siniestralidad-salud.en.mp4" aria-label="Health insurance claims forecasting with AI" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Use case video: health insurance claims forecasting. Simulated example.</figcaption></figure>'), ('From pure premium to technical price', '<p>The technical premium grosses up the pure premium by the loadings for expenses, commissions and margin:</p><p><strong>Technical premium = pure premium ÷ (1 − total loadings)</strong></p><p>Illustrative example: with a pure premium of US$ 400 and loadings of 30%, the technical premium is 400 ÷ 0.70 ≈ <strong>US$ 571</strong>. Commercial decisions, regulation and competition then set the final price.</p>'), ('How to check a pricing model', '<ul><li><strong>Actual versus predicted by decile:</strong> sort policies by predicted cost and compare the average real cost with the average prediction in each decile, weighted by exposure. A good model puts both lines on top of each other.</li><li><strong>Separation:</strong> the cheapest and most expensive deciles should differ clearly in real cost; that is what lets the tariff reward good risks.</li><li><strong>No leakage:</strong> leave out anything known only after the claim, such as reserves or settlement data.</li><li><strong>Stability:</strong> check the model on a later period, not only on a random sample.</li></ul>'), ('How Thorcast.AI helps', '<ul><li>The pure premium / loss cost model sub-type trains a LightGBM regressor with a Tweedie objective, with an exposure column so each policy counts for the time it was in force.</li><li>The evaluation shows actual versus predicted value by decile, weighted by exposure, which is the rate-adequacy check actuaries use.</li><li>The Technical premium decision layer turns the predicted pure premium and your loadings into the technical premium, the combined ratio, the break-even loss ratio and a tariff-band table.</li><li>MJÖ explains which variables drive each prediction and warns about suspicious variables, and alternative data from an email, phone or address adds signals, as in both examples.</li><li>Scoring can run on your own infrastructure, so the data can stay there.</li></ul>')], 'FAQ': [('What is the difference between pure premium and loss ratio?', 'The pure premium is the expected claims cost per unit of exposure, before loadings. The loss ratio divides claims by the premium charged, so it measures how adequate the price was after the fact.'), ('Why model frequency and severity separately?', 'Separate models show whether a segment is expensive because it claims often or because each claim is large. A single Tweedie model of the pure premium is simpler and usually just as accurate for pricing.'), ('What data does an insurance pricing model use?', 'Policy and insured data, the risk object (vehicle, health plan, property), claims history and exposure. Location and alternative data add context.'), ('Does the model set the price?', 'No. It predicts the expected cost. The insurer decides the price, with its loadings, its commercial strategy and the regulation of each market.')], 'MORE': [('fraud-detection-machine-learning.html', 'Fraud detection with machine learning'), ('how-to-run-a-champion-challenger-test.html', 'How to run a champion–challenger test'), ('automl-platform.html', 'AutoML platform'), ('tutorials.html', 'Video tutorials')]}

GROUPLIFE = {'FILE': 'group-life-credit-life-underwriting.html', 'TITLE': 'Group Life and Credit Life Underwriting with AI: Predict the Loss Ratio of Each Contract', 'DESC': 'How insurers use machine learning to underwrite group life and credit life contracts: predict the expected loss ratio before accepting or renewing, a simulated example, what one point of loss ratio is worth, and how to build the model.', 'H1': 'Group life and credit life underwriting with AI', 'TAG': 'GUIDE', 'META': 'Thorcast.AI · Updated December 1, 2026 · 6 min read', 'MODIFIED': '2026-12-01', 'CRUMB': 'Group life underwriting', 'ABOUT': 'Group life and credit life insurance underwriting with machine learning', 'VIDEO': {'src': 'assets/use-cases/insurance/08-colectivos-vida-desgravamen.en.mp4', 'poster': 'assets/use-cases/insurance/08-colectivos-vida-desgravamen-cover.en.webp', 'name': 'Group life and credit life underwriting with AI', 'cap': 'Use case video: group life and credit life underwriting. Simulated example.'}, 'DEF': '<strong>Group life and credit life underwriting with AI</strong> uses machine learning to predict the expected loss ratio of each group contract before the insurer accepts it, renews it or sets its rate. The model learns from the insured members, the policyholder and the claims history, so the insurer can choose and price contracts on expected cost rather than on a few averages.', 'SECTIONS': [(None, '<p>A group contract that claims more than expected costs the insurer for its whole term, and it is often renewed on the same terms. Group business is usually rated with a handful of aggregate figures, such as average age, sector and size, which hide large differences between contracts that look alike.</p>'), ('Group life and credit life', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Group life</th><th>Credit life</th></tr></thead><tbody><tr><td>Policyholder</td><td>An employer, association or other group</td><td>A lender: bank, retailer, credit union</td></tr><tr><td>Who is insured</td><td>Employees or members</td><td>Borrowers, for the balance of their loan</td></tr><tr><td>Useful data</td><td>Age, sex, salary, occupation, sector, size, claims history</td><td>Age, loan amount and term, product, channel, borrower profile, claims history</td></tr><tr><td>Decision</td><td>Accept, renew, rate and set conditions</td><td>Accept the portfolio or channel, rate and set conditions</td></tr></tbody></table></div>'), ('Example: a better portfolio with the same business', '<p>In the simulated example from the video, with the portfolio that Thorcast selects, the loss ratio drops <strong>from 70% to 68.5%</strong>, and <strong>to 67.2% with enriched data</strong>.</p>'), ('What one point of loss ratio is worth', '<p>Each point of loss ratio is one percent of the premium paid back in claims. Illustrative example: on US$ 10 million of annual premium, going from 70% to 67.2% means <strong>US$ 280,000 less in claims a year</strong>, for the same premium.</p>'), ('How to build the model', '<ul><li><strong>Model the insured, then add up the contract.</strong> There are usually few contracts and many insured people. Predicting the expected cost of each member and adding it up gives a stable estimate for every contract, even a new one.</li><li><strong>Use exposure.</strong> Each member counts for the time they were covered, so a member who joined three months ago weighs less than one covered all year.</li><li><strong>Validate on a later period.</strong> Train on past years and check on the most recent one, as the model will be used.</li><li><strong>Leave out what comes after the claim.</strong> Reserves, settlement data or later changes to the contract leak the answer into the model.</li></ul>'), ('How Thorcast.AI helps', '<ul><li>MJÖ trains and compares classification and regression models, including a LightGBM regressor with a Tweedie objective and an exposure column, and warns about suspicious variables.</li><li>Explanations show which variables drive the expected cost of each contract and each insured member.</li><li>Describe your acceptance or pricing rule to MJÖ and get a Customized Decision Layer that shows the loss ratio and the premium kept at every cutoff.</li><li>Alternative data from an email, phone or address adds signals, as in the example, where enriched data lowered the loss ratio from 68.5% to 67.2%.</li><li>Champion–Challenger compares the model with your current rating, and scoring can run on your own infrastructure, so the data can stay there.</li></ul>')], 'FAQ': [('What is credit life insurance?', 'Insurance that pays the outstanding balance of a loan if the borrower dies, and in some products if they become disabled. The lender is usually the policyholder.'), ('Can a model work with few group contracts?', 'Yes, if it learns at the level of the insured members, where there are many more rows, and then adds up the result for each contract.'), ('Does the model decide which contracts to accept?', 'No. It estimates the expected cost. The underwriter decides, with the commercial relationship, the reinsurance and the rules of each market.'), ('How is the result measured?', 'By comparing the real loss ratio of the contracts chosen with the model against those chosen with the current rule, over the same period.')], 'MORE': [('insurance-pricing-claims-cost-model.html', 'Insurance pricing and claims cost'), ('how-to-run-a-champion-challenger-test.html', 'How to run a champion–challenger test'), ('automl-platform.html', 'AutoML platform'), ('tutorials.html', 'Video tutorials')]}
