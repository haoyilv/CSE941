# Manual review of fixed 50-error / 10-correct sample

This is a case-by-case review of the fixed packet in
`manual_audit_50_errors_10_correct.md`. The model evaluated is Gemma 4 with
Gemma-generated legal-rule expansion and ten locally retrieved statutes. A
`gold_hit` flag only tests overlap with the dataset's annotated statute IDs;
it does not by itself prove that the decisive provision was present or absent.
The notes below are interpretations of the benchmark's 2021 statute excerpts,
not current legal advice. `uncertain` flags cases needing legal or annotation
adjudication.

## Ten cases scored correct

| ID | Review | Evidence and reason |
| ---: | --- | --- |
| 470 | Supported | VA Code § 55.1-1208 forbids rental terms waiving statutory rights; the answer No follows. |
| 930 | Correct label, weak reasoning | The model cites a Colorado habitability defense (§ 38-12-508), which does not directly establish that making property uninhabitable is not an eviction ground. The annotated eviction-ground provisions support the No label more directly. |
| 2318 | Correct label, flawed reasoning | The cited injunctive remedy is not damages. Annotated D.C. Code § 42-3509.01(a-1) supplies tenant liability for a specified unlawful eviction, but the model did not use it. |
| 3836 | Supported | VA Code § 55.1-1245 requires notice identifying the breach and a chance to remedy it; the model cites the relevant provision. |
| 5363 | Supported | Colorado § 13-40-112(2) specifies posting plus mailing after diligent unsuccessful personal service, rather than the proposed suitable-person method. |
| 5686 | Correct label, unsupported detail | Nevada § 40.280 specifies mailing as part of secondary service but does not specify the model's claimed overnight-mail requirement. The No answer to certified mail is plausible; its explanation adds unsupported detail. |
| 6511 | Supported | Wyoming § 1-21-1004 lists required summons contents without a jury-right notice. |
| 7317 | Supported with an inference | Wisconsin § 704.07(4) provides rent abatement when a unit is untenantable; that supports lawful withholding, though the model does not spell out the eviction-defense step. |
| 7604 | Supported | Colorado § 13-40-122 uses `writ of restitution`, matching the model's distinction from `warrant of ejectment`. |
| 8092 | Correct label, weak reasoning | Annotated Nebraska § 76-1446 calls the order a `writ of restitution`; the model instead cites another provision's `writ of execution`, which does not directly establish the benchmark's terminology distinction. |

## Fifty cases scored wrong

| ID | Primary reason | Evidence and brief finding |
| ---: | --- | --- |
| 133 | Definition/scope misread | The model saw South Carolina's broad landlord definition but treated a defined class as no specified class; § 27-47-110 also covers manufactured home park lots. |
| 197 | Uncertain: question/label ambiguity | Ohio § 1923.04 requires advance notice before filing, but the wording asks how long rent must be late. The model distinguished these concepts; the benchmark appears to count notice time as the minimum. |
| 407 | Question polarity misread | Delaware § 5301 explicitly prohibits waiver, so the answer to whether the law *specifies whether* waiver is allowed is Yes. The model answered whether waiver is allowed instead. |
| 779 | Retrieval miss: specialized statute | The retrieved residential sections omit Vermont title 10 § 6201's mobile home park owner definition. Gold-passage prompting answered Yes. |
| 805 | Uncertain: statute scope | The model used an Alabama condominium conversion provision (§ 35-8A-412) outside the annotated general residential provisions. It may support a narrower Yes, so this needs scope adjudication. |
| 810 | Uncertain: possible label conflict | The model cited Alabama § 35-9A-442(a), which expressly links refusal of lawful access to termination under § 35-9A-421. Check whether the benchmark's No label excludes that route. |
| 822 | Unsupported composition | Alaska § 34.03.220(a)(2) permits termination for material rental-agreement noncompliance; the model assumed a falsified application is such a breach without identifying the needed agreement term or direct statutory ground. |
| 831 | Unsupported composition | The model inferred an unauthorized-occupant ground from Alaska's generic material lease breach, without a shown occupancy term or explicit ground. |
| 955 | Uncertain: statute scope | Delaware § 7016(a)(3) covers material application misrepresentation for a manufactured-home lot; the benchmark cites general residential grounds. A specialized Yes may be valid for that subtype. |
| 1007 | Unsupported generalization | Florida § 83.56(2)(a)'s unreasonable-disturbance language was used to infer the broad endangerment ground in the question, including violence/DV examples not established by the cited excerpt. |
| 1092 | Uncertain: statute interpretation | Illinois § 9-106.2 concerns a violence-victim affirmative defense and barring perpetrators; the model treated it as an independent domestic-violence eviction ground. The exact scope warrants review. |
| 1387 | Statute scope / unsupported generalization | The model relied on a Nevada manufactured-home nuisance rule rather than the annotated general unlawful-detainer grounds and equated nuisance with the question's endangerment examples. |
| 1456 | Unsupported lease assumption | New York's retrieved provisions do not establish refusal of access as an eviction ground; the model posited an unspecified lease covenant and inferred recovery of possession. |
| 1747 | Uncertain: question/label ambiguity | Utah § 78B-6-802 lists tenant waste and nuisance grounds, while the question merely says the property is made uninhabitable, without saying by whom. The model's landlord-duty interpretation is plausible. |
| 1775 | Uncertain: possible label conflict | Virginia § 55.1-1245 expressly links a material violation of tenant duties in § 55.1-1227 to termination; the model connected damage to that duty. A benchmark No needs checking against the complete sections. |
| 1901 | Exception/partial-payment confusion | Arizona § 33-1371 says a landlord need not accept *partial* payment, but § 33-1368 requires reinstatement when a breach is adequately cured or all past-due rent is tendered before filing. |
| 1965 | Missed cure consequence | Florida § 83.56(3)'s three-day demand allows payment before termination; the model quoted the deadline but inferred that the landlord need not accept a timely cure. |
| 2283 | Uncertain: general versus specific remedy | The model invoked Alaska's prevailing-party fee provision (§ 34.03.350) despite the annotated unlawful-eviction remedy (§ 34.03.210) omitting fees. Whether general fees apply needs adjudication. |
| 2311 | Wrong legal domain | Delaware title 6 § 2523's injunction concerns a different statutory subchapter; it does not establish injunctive relief under the annotated landlord self-help eviction remedy in title 25 § 5313. |
| 2435 | Remedy/violation mismatch | New Jersey § 2A:18-61.6(c)'s penalty for failure to advise a prospective buyer is not automatically a fine for unlawfully evicting a tenant. |
| 2523 | Uncertain: remedy/label scope | Annotated Virginia § 55.1-1210 awards fees for unlawful *entry* or harassing entry, whereas the question asks about unlawful *eviction*. That provision was absent from retrieval, but its fit to the label also needs adjudication. |
| 2604 | Uncertain: possible label conflict | California Government Code § 12955(a) expressly prohibits housing discrimination based on religion, making the benchmark No for religion/creed difficult to reconcile without a narrower eviction-specific reading. |
| 2655 | Unsupported protected-class equivalence | The model treated national origin in Delaware's fair-housing provision as identical to immigration status; the cited statute does not say that. |
| 3287 | Retrieval miss: protected class | The model found Washington's domestic-violence protection but missed § 49.60.222, which lists veteran or military status in the housing discrimination prohibition. |
| 3414 | Uncertain: sale versus conversion scope | Vermont § 4467(d) gives 30 days for sale absent a written lease and § 4467(g) points to longer condominium-conversion notice. The model looked only at the sale subsection; whether the benchmark's Yes applies to an ordinary sale needs review. |
| 3701 | Retrieval miss: notice content | Michigan § 600.5716 explicitly requires the reasons for demand and time to take remedial action; the model did not retrieve it. |
| 3789 | Uncertain: apparent label conflict | Annotated Oregon § 90.392(3)(b) expressly requires a designated termination date, despite the benchmark No. The model cited a narrower manufactured-home provision but its Yes is supported by the gold excerpt too. |
| 3816 | Unsupported notice detail | Tennessee § 66-28-517 requires the violation detail and measures notice from receipt; the model asserted a required termination *date* from another provision without showing that requirement. |
| 4283 | Uncertain: court terminology | Montana permits district, justice, city, or small-claims court for landlord-tenant matters; the question's phrase `state court` may mean a particular court tier rather than any court created by the state. The model collapsed these senses. |
| 4414 | Uncertain: modal wording / label | Ohio § 1923.01 permits county, municipal, *or* common pleas judges. The model treated municipal jurisdiction as excluding common pleas; however, `are cases first heard in` can suggest the usual or required venue, so Yes needs qualification. |
| 4759 | Conjunction misread | Georgia § 44-7-51 requires attempting personal service first; mailing accompanies later posting. The question asks whether *personal service and mail* together are a primary method. |
| 4807 | Conjunction misread | Illinois § 9-107 makes personal service the attempted primary method; posting and mailing are constructive service after failure. The model incorrectly included mail in the primary method. |
| 5375 | Uncertain: service-stage classification | Delaware § 5706(c) permits posting after personal and suitable-person service fail. It is an eventual fallback, but the benchmark calls it No as a `secondary` method, perhaps reserving that term for the immediate next method. |
| 5476 | Wrong action type | Indiana § 32-30-8-8 allows certified mail in a nuisance-property action after due diligence, not necessarily the residential eviction action asked about. |
| 5691 | Publication versus posting | Nevada § 40.280 permits posting plus mailing in the cited circumstance; the question asks for *publication* plus mail. The model silently substituted posting for publication. |
| 5738 | Hierarchy assumption | New York § 735 provides personal delivery or suitable-person delivery plus mailing as service alternatives; it does not establish that the latter is available only *after* the former fails. |
| 5740 | Hierarchy assumption | New York § 735 has conditions for suitable-person and affixation methods, but the model imposed a simple `personal delivery failed` hierarchy on the combined alternatives in the question. |
| 5795 | Hierarchy assumption | Ohio § 1923.06 requires ordinary mailing plus a requested additional method; posting may be one of the service methods, not necessarily a fallback after earlier attempts fail. |
| 5883 | Extra method hallucinated | Tennessee § 29-18-115(a)(2) requires publication procedures and posting when personal service is dispensed with; the cited text does not require the model's added mail. |
| 6483 | Summons versus grounds distinction | Washington § 59.18.365 requires a concise `nature of the action`; that does not necessarily require listing the specific reason for eviction in the summons. |
| 6581 | Unsupported cross-statute consequence | West Virginia § 15-1F-11 incorporates certain military-service protections, but the model did not establish that inability to pay *requires* this pending eviction to halt. Annotated § 37-6-23 concerns a rent tender before trial. |
| 6603 | Counterclaim versus any defense | Alaska § 34.03.190(a) allows a counterclaim for amounts recoverable under the agreement or chapter in specified rent actions; it does not grant `any legal defense` in all eviction actions. |
| 7075 | Unproven procedural defense | North Carolina's housing-discrimination prohibition and general evidence rule do not themselves show the requested discrimination-based *affirmative eviction defense*. The annotated provisions address retaliation and criminal-activity defenses. |
| 8121 | Uncertain: terminology/label conflict | Nevada § 40.420 explicitly defines a `writ of restitution` directed to the sheriff or constable. The question says `Restitution of premises`, a related but nonidentical phrase; whether exact term matching warrants No is unclear. |
| 8171 | Exact legal term confused | New Mexico's retrieved `order of court` for mobile-home removal is not the asked term `order of possession`; the annotated residential provision describes a writ following a restitution judgment. |
| 8215 | Wrong legal action | North Carolina § 1-339.29's `order for possession` follows a public real-property sale, not the tenant eviction procedure, which uses a writ for possession in § 42-36.2. |
| 8699 | Sunday versus all weekends | Maryland § 6-302(b) restricts Sunday service/execution for certain writs; it does not establish a bar on Saturday, which the plural `weekends` requires. |
| 8736 | Military protection overgeneralized | New York Military Law § 309 conditions eviction during service on court leave; the model converted this to mandatory postponement of every eviction writ without addressing the exception or writ stage. |
| 8758 | Wrong postponement mechanism | Oregon § 105.161(3) concerns extending a writ's life after nonenforcement on the sheriff's good-cause showing; it is not the question's tenant-vacate postponement for general good cause. |
| 9021 | Presence versus legal authority | Missouri § 441.060(5) mentions a municipal officer present while the landlord takes possession; that does not empower the municipal police department to *execute the writ*. |

## Synthesis for the meeting

This is a targeted audit of 50 errors from the structured-retrieval run, not a
random estimate of error prevalence across all 500 questions. The following
groups are mutually exclusive *primary review dispositions*; individual cases
can involve more than one mechanism.

| Primary disposition | Cases | What it means |
| --- | ---: | --- |
| Reasoning over available text / question wording | 27 | The answer makes an unsupported inference, misses a qualifier, confuses procedure or remedy, or misreads a conjunction or legal term. Examples: 407 (whether specified versus whether permitted), 1901 (full cure versus partial payment), 5691 (posting versus publication), 6603 (counterclaim versus any defense). |
| Annotated evidence absent from retrieved top ten | 3 | The decisive annotated provision was not retrieved and the gold-passage run answered correctly: 779, 3287, 3701. |
| Wrong statutory domain or action | 4 | The model uses an off-topic provision: 1387 (manufactured-home nuisance), 2311 (unrelated injunction), 5476 (nuisance proceeding), 8215 (public-sale possession order). |
| Uncertain benchmark interpretation / scope / label | 16 | The excerpt and label need closer adjudication; do not count these as proven model reasoning failures. Examples: 810, 1775, 2523, 2604, 3789. |
| **Total** | **50** | |

Among these 50 errors, 32 retrieved at least one annotated statute and 18 did
not. Both the plain BM25 and annotated-evidence conditions answered 17 of these
same 50 correctly. Thus overlap with one annotated citation is not sufficient
evidence of correct legal reasoning, and the retrieval metric cannot by itself
explain all wrong answers. The three clear evidence-absence cases above are a
conservative, case-checked subset of the 18 without annotated overlap.

Of the ten cases scored correct, six have explanations substantially supported
by the cited provisions (470, 3836, 5363, 6511, 7317, 7604), while four have
weak, flawed, or embellished explanations (930, 2318, 5686, 8092). In
particular, case 2318 reaches the correct label while citing an injunction
instead of the damages remedy, and case 5686 invents an overnight-mail detail.

Meeting discussion points: (1) Should questions about *whether the law
specifies* a rule be handled separately from questions about whether conduct
is allowed? (2) Should method comparisons report evidence recall and answer
quality jointly, given the 32 errors with an annotated hit? (3) What is the
intended scope of housing subtypes and related legal procedures? (4) Can the
uncertain labels be adjudicated before being used to explain method failures?
