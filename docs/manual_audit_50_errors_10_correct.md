# Manual HousingQA audit: 50 errors + 10 correct

Prediction file: `results/gemma_structured_rag.jsonl`. Sampling seed: 20261012. Fill every review field from the evidence; do not treat model explanation as verified.

## ERROR — question 133

- Jurisdiction: South Carolina
- Question: Does the law regulating residential evictions specify the type(s) of landlord(s) regulated?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: S.C. CODE § 27-47-110, S.C. CODE § 27-40-210(6)
- Retrieved citations: SC Code § 27-40-710 (2021), SC Code § 27-40-110 (2021), SC Code § 27-40-210 (2021), SC Code § 27-37-10 (2021), SC Code § 27-40-440 (2021), SC Code § 27-40-520 (2021), SC Code § 27-33-50 (2021), SC Code § 27-40-20 (2021), SC Code § 27-40-450 (2021), SC Code § 27-40-730 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: The law defines "landlord" broadly as an owner, lessor, sublessor, or manager of the premises, but it does not specify or limit the regulation to a particular type of landlord (SC Code § 27-40-210).<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- S.C. CODE § 27-47-110: This chapter applies to, regulates, and determines the rights, obligations, and remedies under a rental agreement for a residential manufactured home park lot located within this State. The provisions of the Residential Landlord and Tenant Act in Chapter 40 of Title 27 shall apply to tenancies in manufactured home parks if such application is not inconsistent with or contrary to the provisions of this chapter.
- S.C. CODE § 27-40-210(6): (6) "landlord" means the owner, lessor, or sublessor of the premises, and it also means a manager of the premises who fails to disclose as required by Section 27-40-420;

## ERROR — question 197

- Jurisdiction: Ohio
- Question: Does the law specify a minimum number of days a tenant can be late on rent before the landlord can file an eviction action for nonpayment?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: OHIO REV. CODE § 1923.04
- Retrieved citations: Ohio Rev Code § 1923.02 (2021), Ohio Rev Code § 5321.07 (2021), Ohio Rev Code § 5321.16 (2021), Ohio Rev Code § 1923.061 (2021), Ohio Rev Code § 5321.09 (2021), Ohio Rev Code § 5321.15 (2021), Ohio Rev Code § 3752.11 (2021), Ohio Rev Code § 1923.04 (2021), Ohio Rev Code § 5321.03 (2021), Ohio Rev Code § 2305.131 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: The provided statutes, including Ohio Rev Code § 1923.02 and § 1923.04, establish grounds for eviction and notice requirements but do not specify a minimum number of days rent must be late before an action can be filed.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- OHIO REV. CODE § 1923.04: (A) Except as provided in division (B) or (C) of this section, a party desiring to commence an action under this chapter shall notify the adverse party to leave the premises, for the possession of which the action is about to be brought, three or more days before beginning the action, by certified mail, return receipt requested, or by handing a written copy of the notice to the defendant in person, or by leaving it at the defendant's usual place of abode or at the premises from which the defendant is sought to be evicted.

## ERROR — question 407

- Jurisdiction: Delaware
- Question: Is it specified whether the law allows a landlord to include a lease provision whereby a tenant waives their right to notice?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: DEL. CODE TIT. 25, § 5301, DEL CODE TIT. 25 § 5106
- Retrieved citations: 25 DE Code § 7008. (2021), 25 DE Code § 81-412. (2021), 25 DE Code § 81-302. (2021), 25 DE Code § 7016. (2021), 25 DE Code § 81-320. (2021), 25 DE Code § 7105. (2021), 25 DE Code § 5301. (2021), 25 DE Code § 5514. (2021), 25 DE Code § 5107. (2021), 6 DE Code § 2708. (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: Under 25 DE Code § 5301(a)(1), a rental agreement is prohibited from providing that a tenant agrees to waive or forego rights or remedies under the Code.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- DEL. CODE TIT. 25, § 5301: (a) A rental agreement shall not provide that a tenant:(1) Agrees to waive or forego rights or remedies under this Code;
- DEL CODE TIT. 25 § 5106: (c) The landlord may terminate any rental agreement, other than month-to-month agreements, by giving a minimum of 60 days' written notice to the tenant prior to the expiration of the term of the rental agreement. The notice shall indicate that the agreement shall terminate upon its expiration date. A tenant may terminate a rental agreement by giving a minimum of 60 days' written notice prior to the expiration of the term of the rental agreement that the agreement shall terminate upon its expiration date.

## ERROR — question 779

- Jurisdiction: Vermont
- Question: Does state/territory eviction law explicitly regulate mobile/manufactured home landlords?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: VT. STAT. TIT. 9, §4451, VT. STAT. TIT. 10, §6201
- Retrieved citations: 9 V.S.A. § 4461, 9 V.S.A. § 4462, 9 V.S.A. § 4456, 12 V.S.A. § 4854a, 9 V.S.A. § 4460, 9 V.S.A. § 4465, 9 V.S.A. § 4457, 9 V.S.A. § 4456b, 9 V.S.A. § 4451, 9 V.S.A. § 4472
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: The provided statutes define "dwelling unit" and "landlord" generally but do not contain explicit language specifically regulating mobile or manufactured home landlords.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VT. STAT. TIT. 9, §4451: (4) "Landlord" means the owner, lessor, or where applicable, the sublessor of a residential dwelling unit or the building of which it is a part.
- VT. STAT. TIT. 10, §6201: (7) "Mobile home park owner" or "park owner" means the owners, operators, officers, or managing agents of a mobile home park as well as any person acting through any corporate or other device who has the practical authority to establish rules, policies, or other requirements for the operation of the mobile home park. The term shall not include a stockholder for a corporation owning stock in a mobile home park unless such stockholder has a controlling interest in the corporation and has the practical authority to establish rules, policies, or other requirements for the operation of the mobile home park.

## ERROR — question 805

- Jurisdiction: Alabama
- Question: Can a landlord evict a tenant for removal of unit from market? This includes when the law allows a tenant to be evicted based on: the landlord selling the property; demolition, rehabilitation, or a change in use of the premises; repairs that would require the tenant to lose access to the property; a change to a policy of excluding children; or conversion of a rental property to a condominium, cooperative, or other form of ownership arrangement.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALA. CODE § 35-9A-421(A), ALA. CODE § 35-9A-421(B), ALA. CODE § 35-9A-421(D)(1)-(4), ALA. CODE § 35-9A-501(C)(3), ALA. CODE § 35-9A-501(C)(2), ALA. CODE § 35-9A-501(C)(1), ALA. CODE § 35-9A-501(C)(4), ALA. CODE. § 35-9A-301(1)-(6), ALA. CODE. § 35-9A-301(7), ALA. CODE § 35-9A-441(C)
- Retrieved citations: AL Code § 35-9A-141 (2021), AL Code § 35-9A-461 (2021), AL Code § 35-9A-421 (2021), AL Code § 35-9A-441 (2021), AL Code § 35-8A-412 (2021), AL Code § 35-9A-303 (2021), AL Code § 35-9-5 (2021), AL Code § 35-9-6 (2021), AL Code § 35-9A-423 (2021), AL Code § 35-8A-206 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under AL Code § 35-8A-412, a landlord may terminate a tenancy to convert a building to a condominium by providing at least 60 days' notice.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALA. CODE § 35-9A-421(A): (a) Except as provided in this chapter, if there is a material noncompliance by the tenant with the rental agreement, an intentional misrepresentation of a material fact in a rental agreement or application, or a noncompliance with Section 35-9A-301 materially affecting health and safety, the landlord may deliver a written notice to terminate the lease to the tenant specifying the acts and omissions constituting the breach and that the rental agreement will terminate upon a date not less than seven business days after receipt of the notice. An intentional misrepresentation of a material fact in a rental agreement or application may not be remedied or cured. If the breach is not remedied within the seven business days after receipt of the notice to terminate the lease, the rental agreement shall terminate on the date provided in the notice to terminate the lease unless the tenant adequately remedies the breach before the date specified in the notice, in which case the rental agreement shall not terminate.
- ALA. CODE § 35-9A-421(B): (b) If rent is unpaid when due, the landlord may deliver a written notice to terminate the lease to the tenant specifying the amount of rent and any late fees owed to remedy the breach and that the rental agreement will terminate upon a date not less than seven business days after receipt of the notice. If the breach is not remedied within the seven business days, the rental agreement shall terminate. If a noncompliance of rental agreement occurs under both subsection (a) and this subsection, the seven-day notice period to terminate the lease for nonpayment of rent in this subsection shall govern.
- ALA. CODE § 35-9A-421(D)(1)-(4): (d) Notwithstanding Section 35-9A-141, no breach of any of the terms or obligations of the lease may be cured by a tenant more than two times in any 12-month period except by the express written consent of the landlord. The following acts or omissions by a tenant or occupant shall constitute a noncurable default of the rental agreement, and in such cases the landlord may terminate the rental agreement upon a seven-day notice. The tenant shall have no right to remedy such a default unless the landlord consents. Such acts and omissions include, but are not limited to, the following:(1) Manufacture, cultivation, importation, transportation, possession, furnishing, administering, or use of illegal drugs in the dwelling unit or in the common areas.(2) Illegal use, manufacture, importation, possession, furnishing, or discharging of a firearm or firearm ammunition on the premises of the rental property, except for the use or discharge of a firearm or firearm ammunition in cases of self-defense, defense of a third party, or as permissible in Section 13A-3-23.(3) Criminal assault of a tenant or guest on the premises of the rental property, except in cases of self-defense, defense of a third party, or as permissible in Section 13A-3-23.(4) Any breach involving substantially the same acts or omissions as a breach for which a notice to terminate has previously been provided for by the landlord and cured by the tenant, if the second breach occurs within six months of the first breach.
- ALA. CODE § 35-9A-501(C)(3): (3) compliance with the applicable building or housing code requires alteration, remodeling, or demolition which would effectively deprive the tenant of use of the dwelling unit; or
- ALA. CODE § 35-9A-501(C)(2): (2) the tenant is in default in rent;
- ALA. CODE § 35-9A-501(C)(1): (1) the violation of the applicable building or housing code was caused primarily by lack of reasonable care by the tenant, a member of the tenant's family, or other person on the premises with the tenant's consent;
- ALA. CODE § 35-9A-501(C)(4): (4) other material violations of the lease.
- ALA. CODE. § 35-9A-301(1)-(6): (1) comply with all obligations primarily imposed upon tenants by applicable provisions of building and housing codes materially affecting health and safety;(2) keep that part of the premises that the tenant occupies and uses as clean and safe as the condition of the premises permit;(3) dispose from the dwelling unit all ashes, garbage, rubbish, and other waste in a clean and safe manner;(4) keep all plumbing fixtures in the dwelling unit or used by the tenant as clear as their condition permits;(5) use in a reasonable manner all electrical, plumbing, sanitary, heating, ventilating, air-conditioning, and other facilities and appliances including elevators in the premises;(6) not deliberately or negligently destroy, deface, damage, impair, or remove any part of the premises; or knowingly, recklessly, or negligently permit any person to do so; and
- ALA. CODE. § 35-9A-301(7): (7) conduct himself or herself and require other persons on the premises with the tenant's consent to conduct themselves in a manner that will not disturb the neighbors' peaceful enjoyment of the premises.
- ALA. CODE § 35-9A-441(C): (c) If a tenant remains in possession without the landlord's consent after expiration of the term of the rental agreement or its termination, the landlord may bring an action for possession and if the tenant's holdover is willful and not in good faith the landlord may also recover an amount equal to not more than three month's periodic rent or the actual damages sustained by the landlord, whichever is greater, and reasonable attorney's fees. If the landlord consents to the tenant's continued occupancy, subsection (d) of Section 35-9A-161 applies.

## ERROR — question 810

- Jurisdiction: Alabama
- Question: Can a landlord evict a tenant for refusal to allow the landlord lawful access to the unit?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALA. CODE § 35-9A-421(A), ALA. CODE § 35-9A-421(B), ALA. CODE § 35-9A-421(D)(1)-(4), ALA. CODE § 35-9A-501(C)(3), ALA. CODE § 35-9A-501(C)(2), ALA. CODE § 35-9A-501(C)(1), ALA. CODE § 35-9A-501(C)(4), ALA. CODE. § 35-9A-301(1)-(6), ALA. CODE. § 35-9A-301(7), ALA. CODE § 35-9A-441(C)
- Retrieved citations: AL Code § 35-9A-303 (2021), AL Code § 35-9A-421 (2021), AL Code § 35-9A-461 (2021), AL Code § 35-9A-401 (2021), AL Code § 35-9A-442 (2021), AL Code § 35-9A-141 (2021), AL Code § 35-9A-422 (2021), AL Code § 35-9A-424 (2021), AL Code § 35-9A-423 (2021), AL Code § 35-9-5 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under AL Code § 35-9A-442(a), if a tenant refuses to allow lawful access, the landlord may terminate the rental agreement pursuant to Section 35-9A-421.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALA. CODE § 35-9A-421(A): (a) Except as provided in this chapter, if there is a material noncompliance by the tenant with the rental agreement, an intentional misrepresentation of a material fact in a rental agreement or application, or a noncompliance with Section 35-9A-301 materially affecting health and safety, the landlord may deliver a written notice to terminate the lease to the tenant specifying the acts and omissions constituting the breach and that the rental agreement will terminate upon a date not less than seven business days after receipt of the notice. An intentional misrepresentation of a material fact in a rental agreement or application may not be remedied or cured. If the breach is not remedied within the seven business days after receipt of the notice to terminate the lease, the rental agreement shall terminate on the date provided in the notice to terminate the lease unless the tenant adequately remedies the breach before the date specified in the notice, in which case the rental agreement shall not terminate.
- ALA. CODE § 35-9A-421(B): (b) If rent is unpaid when due, the landlord may deliver a written notice to terminate the lease to the tenant specifying the amount of rent and any late fees owed to remedy the breach and that the rental agreement will terminate upon a date not less than seven business days after receipt of the notice. If the breach is not remedied within the seven business days, the rental agreement shall terminate. If a noncompliance of rental agreement occurs under both subsection (a) and this subsection, the seven-day notice period to terminate the lease for nonpayment of rent in this subsection shall govern.
- ALA. CODE § 35-9A-421(D)(1)-(4): (d) Notwithstanding Section 35-9A-141, no breach of any of the terms or obligations of the lease may be cured by a tenant more than two times in any 12-month period except by the express written consent of the landlord. The following acts or omissions by a tenant or occupant shall constitute a noncurable default of the rental agreement, and in such cases the landlord may terminate the rental agreement upon a seven-day notice. The tenant shall have no right to remedy such a default unless the landlord consents. Such acts and omissions include, but are not limited to, the following:(1) Manufacture, cultivation, importation, transportation, possession, furnishing, administering, or use of illegal drugs in the dwelling unit or in the common areas.(2) Illegal use, manufacture, importation, possession, furnishing, or discharging of a firearm or firearm ammunition on the premises of the rental property, except for the use or discharge of a firearm or firearm ammunition in cases of self-defense, defense of a third party, or as permissible in Section 13A-3-23.(3) Criminal assault of a tenant or guest on the premises of the rental property, except in cases of self-defense, defense of a third party, or as permissible in Section 13A-3-23.(4) Any breach involving substantially the same acts or omissions as a breach for which a notice to terminate has previously been provided for by the landlord and cured by the tenant, if the second breach occurs within six months of the first breach.
- ALA. CODE § 35-9A-501(C)(3): (3) compliance with the applicable building or housing code requires alteration, remodeling, or demolition which would effectively deprive the tenant of use of the dwelling unit; or
- ALA. CODE § 35-9A-501(C)(2): (2) the tenant is in default in rent;
- ALA. CODE § 35-9A-501(C)(1): (1) the violation of the applicable building or housing code was caused primarily by lack of reasonable care by the tenant, a member of the tenant's family, or other person on the premises with the tenant's consent;
- ALA. CODE § 35-9A-501(C)(4): (4) other material violations of the lease.
- ALA. CODE. § 35-9A-301(1)-(6): (1) comply with all obligations primarily imposed upon tenants by applicable provisions of building and housing codes materially affecting health and safety;(2) keep that part of the premises that the tenant occupies and uses as clean and safe as the condition of the premises permit;(3) dispose from the dwelling unit all ashes, garbage, rubbish, and other waste in a clean and safe manner;(4) keep all plumbing fixtures in the dwelling unit or used by the tenant as clear as their condition permits;(5) use in a reasonable manner all electrical, plumbing, sanitary, heating, ventilating, air-conditioning, and other facilities and appliances including elevators in the premises;(6) not deliberately or negligently destroy, deface, damage, impair, or remove any part of the premises; or knowingly, recklessly, or negligently permit any person to do so; and
- ALA. CODE. § 35-9A-301(7): (7) conduct himself or herself and require other persons on the premises with the tenant's consent to conduct themselves in a manner that will not disturb the neighbors' peaceful enjoyment of the premises.
- ALA. CODE § 35-9A-441(C): (c) If a tenant remains in possession without the landlord's consent after expiration of the term of the rental agreement or its termination, the landlord may bring an action for possession and if the tenant's holdover is willful and not in good faith the landlord may also recover an amount equal to not more than three month's periodic rent or the actual damages sustained by the landlord, whichever is greater, and reasonable attorney's fees. If the landlord consents to the tenant's continued occupancy, subsection (d) of Section 35-9A-161 applies.

## ERROR — question 822

- Jurisdiction: Alaska
- Question: Can a landlord evict a tenant for material falsification on the rental application?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALASKA STAT. § 9.45.690, ALASKA STAT. § 34.03.220(A)(1), ALASKA STAT. § 34.03.220(B), ALASKA STAT. § 34.03.220(A)(2), ALASKA STAT. § 34.03.290(C), ALASKA STAT. § 34.03.310(C)(1)-(7), ALASKA STAT. § 34.03.120(A)
- Retrieved citations: AK Stat § 34.03.220 (2021), AK Stat § 34.03.020 (2021), AK Stat § 34.03.230 (2021), AK Stat § 09.45.090 (2021), AK Stat § 34.03.310 (2021), AK Stat § 34.03.160 (2021), AK Stat § 34.03.240 (2021), AK Stat § 34.03.170 (2021), AK Stat § 34.03.290 (2021), AK Stat § 34.03.270 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under AK Stat § 34.03.220(a)(2), a landlord may deliver a notice to quit if there is a material noncompliance by the tenant with the rental agreement.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALASKA STAT. § 9.45.690: Unless otherwise provided in the lease, a landlord has a right to re-enter leased premises when a tenant fails to pay rent, and may bring action to recover the possession of the premises and the action is equivalent to a demand of the rent. If, at any time before judgment, the lessee or a successor in interest pays the amount of rent in arrears with interest and costs of the action and performs the other covenants or agreements, the lessee or successor is entitled to continue in possession unless otherwise provided in the lease.
- ALASKA STAT. § 34.03.220(A)(1): (1) if the tenant or someone in the tenant's control deliberately inflicts substantial damage to the premises in breach of AS 34.03.120(a)(5) or the tenant engages in or permits another to engage in prostitution or another illegal activity at the premises in breach of AS 34.03.120(b), the landlord may deliver a written notice to quit to the tenant under AS 09.45.100--09.45.105 specifying the act or activity constituting the breach and specifying that the rental agreement will terminate on a date that is not less than 24 hours or more than five days after service of the notice; for purposes of this paragraph, damage to premises is “substantial” if the loss, destruction, or defacement of property attributable to the deliberate infliction of damage to the premises exceeds $400;
- ALASKA STAT. § 34.03.220(B): (b) If rent is unpaid when due and the tenant fails to pay rent in full within seven days after written notice by the landlord of nonpayment and the intention to terminate the rental agreement if the rent is not paid within that period of time, the tenancy terminates unless the landlord agrees to allow the tenant to remain in occupancy, and the landlord may terminate the rental agreement and immediately recover possession of the rental unit. Only one written notice of default need be given the tenant by the landlord as to any one default. A landlord who has given written notice to the tenant under this subsection may accept a partial payment of the rent due under the rental agreement and extend the date for the eviction accordingly.
- ALASKA STAT. § 34.03.220(A)(2): (2) if there is a material noncompliance by the tenant with the rental agreement, or if there is noncompliance with AS 34.03.120, other than deliberate infliction of substantial damage to the premises or other than noncompliance as to a utility service for which the provisions of (e) of this section apply, materially affecting health and safety, the landlord may deliver a written notice to quit to the tenant under AS 09.45.100--09.45.110 specifying the acts and omissions constituting the breach and specifying that the rental agreement will terminate on a date not less than 10 days after service of the notice; if the breach is not remedied, the rental agreement terminates as provided in the notice subject to the provisions of this section; if the breach is remediable by repairs or the payment of damages or otherwise and the tenant adequately remedies the breach before the date specified in the notice, the rental agreement will not terminate; in the absence of due care by the tenant, if substantially the same act or omission that constituted a prior noncompliance of which notice was given recurs within six months, the landlord may terminate the rental agreement upon at least five days' written notice to quit specifying the breach and the date of termination of the rental agreement.
- ALASKA STAT. § 34.03.290(C): (c) If the tenant remains in possession without the landlord's consent after expiration of the term of the rental agreement or after its termination under (a) or (b) of this section, the landlord may, after serving a notice to quit to the tenant under AS 09.45.100-09.45.105, bring an action for possession and if the tenant's holdover is wilful and not in good faith the landlord, in addition, may recover an amount not to exceed one and one-half times the actual damages. If the landlord consents to the tenant's continued occupancy, AS 34.03.020 applies.
- ALASKA STAT. § 34.03.310(C)(1)-(7): (c) Notwithstanding (a) and (b) of this section, after serving a notice to quit to the tenant under AS 09.45.100-09.45.105, a landlord may bring an action for possession if(1) the tenant is in default in rent;(2) compliance with the applicable building or housing code requires alteration, remodeling, or demolition that would effectively deprive the tenant of use of the dwelling unit;(3) the tenant is committing waste or a nuisance, or is using the dwelling unit for an illegal purpose or for other than living or dwelling purposes in violation of the rental agreement;(4) the landlord seeks in good faith to recover possession of the dwelling unit for personal purposes;(5) the landlord seeks in good faith to recover possession of the dwelling unit for the purpose of substantially altering, remodeling, or demolishing the premises;(6) the landlord seeks in good faith to recover possession of the dwelling unit for the purpose of immediately terminating for at least six months use of the dwelling unit as a dwelling unit; or(7) the landlord has in good faith contracted to sell the property, and the contract of sale contains a representation by the purchaser corresponding to (4), (5) or (6) of this subsection.
- ALASKA STAT. § 34.03.120(A): (a) The tenant (1) shall keep that part of the premises occupied and used by the tenant as clean and safe as the condition of the premises permit; (2) shall dispose all ashes, rubbish, garbage, and other waste from the dwelling unit in a clean and safe manner; (3) shall keep all plumbing fixtures in the dwelling unit or used by the tenant as clean as their condition permits; (4) shall use in a reasonable manner all electrical, plumbing, sanitary, heating, ventilating, air-conditioning, kitchen, and other facilities and appliances, including elevators, in the premises; (5) may not deliberately or negligently destroy, deface, damage, impair, or remove a part of the premises or knowingly permit any person to do so; (6) may not unreasonably disturb, or permit others on the premises with the tenant's consent to unreasonably disturb, a neighbor's peaceful enjoyment of the premises; (7) shall maintain smoke detection devices and carbon monoxide detection devices as required under AS 18.70.095; (8) may not, except in an emergency when the landlord cannot be contacted after reasonable effort to do so, change the locks on doors of the premises without first securing the written agreement of the landlord and, immediately after changing the locks, providing the landlord a set of keys to all doors for which locks have been changed; in an emergency, the tenant may change the locks and shall, within five days, provide the landlord a set of keys to all doors for which locks have been changed

## ERROR — question 831

- Jurisdiction: Alaska
- Question: Can a landlord evict a tenant for having unauthorized occupants?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALASKA STAT. § 9.45.690, ALASKA STAT. § 34.03.220(A)(1), ALASKA STAT. § 34.03.220(B), ALASKA STAT. § 34.03.220(A)(2), ALASKA STAT. § 34.03.290(C), ALASKA STAT. § 34.03.310(C)(1)-(7), ALASKA STAT. § 34.03.120(A)
- Retrieved citations: AK Stat § 34.03.220 (2021), AK Stat § 34.03.225 (2021), AK Stat § 09.45.090 (2021), AK Stat § 09.45.105 (2021), AK Stat § 34.03.160 (2021), AK Stat § 34.03.290 (2021), AK Stat § 34.03.240 (2021), AK Stat § 34.03.020 (2021), AK Stat § 34.03.230 (2021), AK Stat § 34.03.180 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: A landlord may evict a tenant for material noncompliance with the rental agreement under AK Stat § 34.03.220(a)(2).<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALASKA STAT. § 9.45.690: Unless otherwise provided in the lease, a landlord has a right to re-enter leased premises when a tenant fails to pay rent, and may bring action to recover the possession of the premises and the action is equivalent to a demand of the rent. If, at any time before judgment, the lessee or a successor in interest pays the amount of rent in arrears with interest and costs of the action and performs the other covenants or agreements, the lessee or successor is entitled to continue in possession unless otherwise provided in the lease.
- ALASKA STAT. § 34.03.220(A)(1): (1) if the tenant or someone in the tenant's control deliberately inflicts substantial damage to the premises in breach of AS 34.03.120(a)(5) or the tenant engages in or permits another to engage in prostitution or another illegal activity at the premises in breach of AS 34.03.120(b), the landlord may deliver a written notice to quit to the tenant under AS 09.45.100--09.45.105 specifying the act or activity constituting the breach and specifying that the rental agreement will terminate on a date that is not less than 24 hours or more than five days after service of the notice; for purposes of this paragraph, damage to premises is “substantial” if the loss, destruction, or defacement of property attributable to the deliberate infliction of damage to the premises exceeds $400;
- ALASKA STAT. § 34.03.220(B): (b) If rent is unpaid when due and the tenant fails to pay rent in full within seven days after written notice by the landlord of nonpayment and the intention to terminate the rental agreement if the rent is not paid within that period of time, the tenancy terminates unless the landlord agrees to allow the tenant to remain in occupancy, and the landlord may terminate the rental agreement and immediately recover possession of the rental unit. Only one written notice of default need be given the tenant by the landlord as to any one default. A landlord who has given written notice to the tenant under this subsection may accept a partial payment of the rent due under the rental agreement and extend the date for the eviction accordingly.
- ALASKA STAT. § 34.03.220(A)(2): (2) if there is a material noncompliance by the tenant with the rental agreement, or if there is noncompliance with AS 34.03.120, other than deliberate infliction of substantial damage to the premises or other than noncompliance as to a utility service for which the provisions of (e) of this section apply, materially affecting health and safety, the landlord may deliver a written notice to quit to the tenant under AS 09.45.100--09.45.110 specifying the acts and omissions constituting the breach and specifying that the rental agreement will terminate on a date not less than 10 days after service of the notice; if the breach is not remedied, the rental agreement terminates as provided in the notice subject to the provisions of this section; if the breach is remediable by repairs or the payment of damages or otherwise and the tenant adequately remedies the breach before the date specified in the notice, the rental agreement will not terminate; in the absence of due care by the tenant, if substantially the same act or omission that constituted a prior noncompliance of which notice was given recurs within six months, the landlord may terminate the rental agreement upon at least five days' written notice to quit specifying the breach and the date of termination of the rental agreement.
- ALASKA STAT. § 34.03.290(C): (c) If the tenant remains in possession without the landlord's consent after expiration of the term of the rental agreement or after its termination under (a) or (b) of this section, the landlord may, after serving a notice to quit to the tenant under AS 09.45.100-09.45.105, bring an action for possession and if the tenant's holdover is wilful and not in good faith the landlord, in addition, may recover an amount not to exceed one and one-half times the actual damages. If the landlord consents to the tenant's continued occupancy, AS 34.03.020 applies.
- ALASKA STAT. § 34.03.310(C)(1)-(7): (c) Notwithstanding (a) and (b) of this section, after serving a notice to quit to the tenant under AS 09.45.100-09.45.105, a landlord may bring an action for possession if(1) the tenant is in default in rent;(2) compliance with the applicable building or housing code requires alteration, remodeling, or demolition that would effectively deprive the tenant of use of the dwelling unit;(3) the tenant is committing waste or a nuisance, or is using the dwelling unit for an illegal purpose or for other than living or dwelling purposes in violation of the rental agreement;(4) the landlord seeks in good faith to recover possession of the dwelling unit for personal purposes;(5) the landlord seeks in good faith to recover possession of the dwelling unit for the purpose of substantially altering, remodeling, or demolishing the premises;(6) the landlord seeks in good faith to recover possession of the dwelling unit for the purpose of immediately terminating for at least six months use of the dwelling unit as a dwelling unit; or(7) the landlord has in good faith contracted to sell the property, and the contract of sale contains a representation by the purchaser corresponding to (4), (5) or (6) of this subsection.
- ALASKA STAT. § 34.03.120(A): (a) The tenant (1) shall keep that part of the premises occupied and used by the tenant as clean and safe as the condition of the premises permit; (2) shall dispose all ashes, rubbish, garbage, and other waste from the dwelling unit in a clean and safe manner; (3) shall keep all plumbing fixtures in the dwelling unit or used by the tenant as clean as their condition permits; (4) shall use in a reasonable manner all electrical, plumbing, sanitary, heating, ventilating, air-conditioning, kitchen, and other facilities and appliances, including elevators, in the premises; (5) may not deliberately or negligently destroy, deface, damage, impair, or remove a part of the premises or knowingly permit any person to do so; (6) may not unreasonably disturb, or permit others on the premises with the tenant's consent to unreasonably disturb, a neighbor's peaceful enjoyment of the premises; (7) shall maintain smoke detection devices and carbon monoxide detection devices as required under AS 18.70.095; (8) may not, except in an emergency when the landlord cannot be contacted after reasonable effort to do so, change the locks on doors of the premises without first securing the written agreement of the landlord and, immediately after changing the locks, providing the landlord a set of keys to all doors for which locks have been changed; in an emergency, the tenant may change the locks and shall, within five days, provide the landlord a set of keys to all doors for which locks have been changed

## ERROR — question 955

- Jurisdiction: Delaware
- Question: Can a landlord evict a tenant for material falsification on the rental application?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: DEL. CODE TIT. 10, § 7107, DEL CODE TIT. 25 § 5513, DEL. CODE TIT. 25, § 5702, DEL CODE TIT. 25 § 5502
- Retrieved citations: 25 DE Code § 5513. (2021), 25 DE Code § 5302. (2021), 25 DE Code § 5512. (2021), 25 DE Code § 7021. (2021), 25 DE Code § 7016. (2021), 25 DE Code § 7105. (2021), 24 DE Code § 2936. (2021), 25 DE Code § 5507. (2021), 25 DE Code § 7046. (2021), 10 DE Code § 7107. (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under 25 DE Code § 7016(a)(3), a landlord may terminate a rental agreement immediately if there is clear and convincing evidence of a material misrepresentation on a tenant's application to rent a lot in a manufactured home community.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- DEL. CODE TIT. 10, § 7107: It shall be an affirmative defense for the owner or landlord to establish, by a preponderance of the evidence, that said owner or landlord attempted to abate the alleged criminal nuisance prior to receiving notice in writing of the State's intent to bring a criminal nuisance abatement action regarding the premises. Examples of actions that are indicia of attempts to abate alleged criminal nuisances include but are not limited to:
- DEL CODE TIT. 25 § 5513: (a) If the tenant breaches any rule or covenant which is material to the rental agreement, the landlord shall notify the tenant of such breach in writing, and shall allow at least 7 days after such notice for remedy or correction of the breach. This section shall not apply to late payment of rent which is covered under § 5502of this title.(1) Such notice shall substantially specify the rule allegedly breached and advise the tenant that, if the violation continues after 7 days, the landlord may terminate the rental agreement and bring an action for summary possession. Such notice shall also state that it is given pursuant to this section, and if the tenant commits a substantially similar breach within 1 year, the landlord may rely upon such notice as grounds for initiating an action for summary possession. The issuance of a notice pursuant to this section does not establish that the initial breach of the rental agreement actually occurred for purposes of this section.(2) If the tenant's breach can be remedied by the landlord, as by cleaning, repairing, replacing a damaged item or the like, the landlord may so remedy the tenant's breach and bill the tenant for the actual and reasonable costs of such remedy. Such billing shall be due and payable as additional rent, immediately upon receipt.(3) If the tenant's breach of a rule or covenant also constitutes a material breach of an obligation imposed upon tenants by a municipal, county or state code, ordinance or statute, the landlo
- DEL. CODE TIT. 25, § 5702: Unless otherwise agreed in a written rental agreement, an action for summary possession may be maintained under this chapter because:
(1) The tenant unlawfully continues in possession of any part of the premises after the expiration of the rental agreement without the permission of the landlord or, where a new tenant is entitled to possession, without the permission of the new tenant;
(2) The tenant has wrongfully failed to pay the agreed rent;
(6) The tenant holds over for more than 5 days after the property has been duly sold upon the foreclosure of a mortgage and the title has been duly perfected;
(7) The rightful tenant of the rental unit has been wrongfully ousted;
(8) The tenant refuses to yield possession of the rental unit rendered partially or wholly unusable by fire or casualty, and the landlord requires possession for the purpose of effecting repairs of the damage;
(9) The tenant is convicted of a class A misdemeanor or any felony during the term of tenancy which caused or threatened to cause irreparable harm to any person or property;
(10) A rental agreement for a commercial rental unit provides grounds for an action for summary possession to be maintained;
(11) Or, if, and only if, it pertains to manufactured home lots, for any of the grounds set forth in the Manufactured Home Owners and Community Owners Act, as amended; or
(12) The tenant who is the sole tenant under the rental agreement has died and become the deceased sole tenant under the residential rental a
- DEL CODE TIT. 25 § 5502: (a) A landlord or the landlord's agent may, any time after rent is due, including the time period between the date the rent is due and the date under this Code when late fees may be imposed, demand payment thereof and notify the tenant in writing that unless payment is made within a time mentioned in such notice, to be not less than 5 days after the date notice was given or sent, the rental agreement shall be terminated. If the tenant remains in default, the landlord may thereafter bring an action for summary possession of the dwelling unit or any other proper proceeding, action or suit for possession.

## ERROR — question 1007

- Jurisdiction: Florida
- Question: Can a landlord evict a tenant for endangering another person? This includes instances when the law allows for eviction of a tenant if: their behavior or the behavior of members of their family adversely affects the health or safety of other tenants, or the landlord or their representatives; the tenant or a guest are a perpetrator of violence; or the presence of a domestic violence offender at the tenant’s premises results in violent disturbances that pose a threat to the safety of other residents.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: FLA. STAT. § 83.56, FLA. STAT. § 83.58, FLA. STAT. § 83.56, FLA. STAT. § 83.51, FLA. STAT. § 83.56
- Retrieved citations: FL Stat § 83.56 (2021), FL Stat § 723.061 (2021), FL Stat § 381.00895 (2021), FL Stat § 83.575 (2021), FL Stat § 83.64 (2021), FL Stat § 83.63 (2021), FL Stat § 39.301 (2021), FL Stat § 83.43 (2021), FL Stat § 715.104 (2021), FL Stat § 720.316 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under FL Stat § 83.56(2)(a), a landlord may terminate a rental agreement if a tenant's noncompliance involves a subsequent or continuing unreasonable disturbance or destruction/misuse of property.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- FLA. STAT. § 83.56: (3) If the tenant fails to pay rent when due and the default continues for 3 days, excluding Saturday, Sunday, and legal holidays, after delivery of written demand by the landlord for payment of the rent or possession of the premises, the landlord may terminate the rental agreement. Legal holidays for the purpose of this section shall be court-observed holidays only. The 3-day notice shall contain a statement in substantially the following form:
- FLA. STAT. § 83.58: If the tenant holds over and continues in possession of the dwelling unit or any part thereof after the expiration of the rental agreement without the permission of the landlord, the landlord may recover possession of the dwelling unit in the manner provided for in s. 83.59. The landlord may also recover double the amount of rent due on the dwelling unit, or any part thereof, for the period during which the tenant refuses to surrender possession.
- FLA. STAT. § 83.56: (b) If such noncompliance is of a nature that the tenant should be given an opportunity to cure it, deliver a written notice to the tenant specifying the noncompliance, including a notice that, if the noncompliance is not corrected within 7 days from the date that the written notice is delivered, the landlord shall terminate the rental agreement by reason thereof. Examples of such noncompliance include, but are not limited to, activities in contravention of the lease or this part such as having or permitting unauthorized pets, guests, or vehicles; parking in an unauthorized manner or permitting such parking; or failing to keep the premises clean and sanitary. If such noncompliance recurs within 12 months after notice, an eviction action may commence without delivering a subsequent notice pursuant to paragraph (a) or this paragraph. The notice shall be in substantially the following form:You are hereby notified that (cite the noncompliance) . Demand is hereby made that you remedy the noncompliance within 7 days of receipt of this notice or your lease shall be deemed terminated and you shall vacate the premises upon such termination. If this same conduct or conduct of a similar nature is repeated within 12 months, your tenancy is subject to termination without further warning and without your being given an opportunity to cure the noncompliance.
- FLA. STAT. § 83.51: 1. The extermination of rats, mice, roaches, ants, wood-destroying organisms, and bedbugs. When vacation of the premises is required for such extermination, the landlord is not liable for damages but shall abate the rent. The tenant must temporarily vacate the premises for a period of time not to exceed 4 days, on 7 days' written notice, if necessary, for extermination pursuant to this subparagraph.
- FLA. STAT. § 83.56: (a) If such noncompliance is of a nature that the tenant should not be given an opportunity to cure it or if the noncompliance constitutes a subsequent or continuing noncompliance within 12 months of a written warning by the landlord of a similar violation, deliver a written notice to the tenant specifying the noncompliance and the landlord's intent to terminate the rental agreement by reason thereof. Examples of noncompliance which are of a nature that the tenant should not be given an opportunity to cure include, but are not limited to, destruction, damage, or misuse of the landlord's or other tenants' property by intentional act or a subsequent or continued unreasonable disturbance. In such event, the landlord may terminate the rental agreement, and the tenant shall have 7 days from the date that the notice is delivered to vacate the premises. The notice shall be in substantially the following form:You are advised that your lease is terminated effective immediately. You shall have 7 days from the delivery of this letter to vacate the premises. This action is taken because (cite the noncompliance) .

## ERROR — question 1092

- Jurisdiction: Illinois
- Question: Can a landlord evict a tenant for committing domestic violence? This includes when the a tenant can be evicted if they are a domestic violence offender, or if they endanger another tenant and are subject to a protective order or criminal complaint for domestic abuse.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: 735 ILL. COMP. STAT. 5/9-210, 735 ILL. COMP. STAT. 5/9-209, 735 ILL. COMP. STAT. 5/9-120, 735 ILL. COMP. STAT. 5/9-202, 735 ILL. COMP. STAT. 5/9-203, 735 ILL. COMP. STAT. 5/9-102, 735 ILL. COMP. STAT. 5/9-111
- Retrieved citations: 735 ILCS 5/9-106.2, 735 ILCS 5/9-106.3, 65 ILCS 5/1-2-1.5, 55 ILCS 5/5-1005.10, 735 ILCS 5/9-118, 735 ILCS 5/9-121.5, 735 ILCS 5/9-209, 735 ILCS 5/9-207, 735 ILCS 5/9-104.2, 735 ILCS 5/9-119
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under 735 ILCS 5/9-106.2, a landlord may seek possession against a tenant who perpetrated violence or if their continued tenancy poses an actual and imminent threat to others.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- 735 ILL. COMP. STAT. 5/9-210: When default is made in any of the terms of a lease, it is not necessary to give more than 10 days' notice to quit, or of the termination of such tenancy, and the same may be terminated on giving such notice to quit at any time after such default in any of the terms of such lease. Such notice may be substantially in the following form: "To A.B.: You are hereby notified that in consequence of your default in (here insert the character of the default) of the premises now occupied by you, being, etc., (here describe the premises) I have elected to terminate your lease, and you are hereby notified to quit and deliver up possession of the same to me within 10 days of this date (dated, etc.)." The notice is to be signed by the lessor or his or her agent, and no other notice or demand of possession or termination of such tenancy is necessary.
- 735 ILL. COMP. STAT. 5/9-209: A landlord or his or her agent may, any time after rent is due, demand payment thereof and notify the tenant, in writing, that unless payment is made within a time mentioned in such notice, not less than 5 days after service thereof, the lease will be terminated. If the tenant does not pay the rent due within the time stated in the notice under this Section, the landlord may consider the lease ended and commence an eviction or ejectment action without further notice or demand. A claim for rent may be joined in the complaint, including a request for the pro rata amount of rent due for any period that a judgment is stayed, and a judgment obtained for the amount of rent found due, in any action or proceeding brought, in an eviction action under this Section. Notice made pursuant to this Section shall, as hereinafter stated, not be invalidated by payments of past due rent demanded in the notice, when the payments do not, at the end of the notice period, total the amount demanded in the notice. The landlord may, however, agree in writing to continue the lease in exchange for receiving partial payment. To prevent invalidation, the notice must prominently state: "Only FULL PAYMENT of the rent demanded in this notice will waive the landlord's right to terminate the lease under this notice, unless the landlord agrees in writing to continue the lease in exchange for receiving partial payment." Collection by the landlord of past rent due after the filing of a suit for eviction or ejectm
- 735 ILL. COMP. STAT. 5/9-120: (a) If any lessee or occupant, on one or more occasions, uses or permits the use of leased premises for the commission of any act that would constitute a felony or a Class A misdemeanor under the laws of this State, the lease or rental agreement shall, at the option of the lessor or the lessor's assignee become void, and the owner or lessor shall be entitled to recover possession of the leased premises as against a tenant holding over after the expiration of his or her term. A written lease shall notify the lessee that if any lessee or occupant, on one or more occasions, uses or permits the use of the leased premises for the commission of a felony or Class A misdemeanor under the laws of this State, the lessor shall have the right to void the lease and recover the leased premises. Failure to include this language in a written lease or the use of an oral lease shall not waive or impair the rights of the lessor or lessor's assignee under this Section or the lease. This Section shall not be construed so as to diminish the rights of a lessor, if any, to terminate a lease for other reasons permitted under law or pursuant to the lease agreement. (b) The owner or lessor may bring an eviction action, or, if the State's Attorney of the county in which the real property is located or the corporation counsel of the municipality in which the real property is located agrees, assign to that State's Attorney or corporation counsel the right to bring an eviction action on behalf of the owner
- 735 ILL. COMP. STAT. 5/9-202: If any tenant or any person who is in or comes into possession of any lands, tenements or hereditaments, by, from or under, or by collusion with the tenant, wilfully holds over any lands, tenements or hereditaments, after the expiration of his or her term or terms, and after demand made in writing, for the possession thereof, by his or her landlord, or the person to whom the remainder or reversion of such lands, tenements or hereditaments belongs, the person so holding over, shall, for the time the landlord or rightful owner is so kept out of possession, pay to the person so kept out of possession, or his or her legal representatives, at the rate of double the yearly value of the lands, tenements or hereditaments so detained to be recovered by a civil action.
- 735 ILL. COMP. STAT. 5/9-203: If any tenant gives notice of his or her intention to quit the premises which are held by him or her, at a time mentioned in such notice, at which time the tenant would have a right to quit by the lease, and does not accordingly deliver up possession thereof, such tenant shall pay to the landlord or lessor double the rent or sum which would otherwise be due, to be collected in the same manner as the rent otherwise due should have been collected.
- 735 ILL. COMP. STAT. 5/9-102: (a) The person entitled to the possession of lands or tenements may be restored thereto under any of the following circumstances: (1) When a forcible entry is made thereon. (2) When a peaceable entry is made and the possession unlawfully withheld. (3) When entry is made into vacant or unoccupied lands or tenements without right or title. (4) When any lessee of the lands or tenements, or any person holding under such lessee, holds possession without right after the termination of the lease or tenancy by its own limitation, condition or terms, or by notice to quit or otherwise. (5) When a vendee having obtained possession under a written or verbal agreement to purchase lands or tenements, and having failed to comply with the agreement, withholds possession thereof, after demand in writing by the person entitled to such possession; provided, however, that any such agreement for residential real estate as defined in the Illinois Mortgage Foreclosure Law entered into on or after July 1, 1987 where the purchase price is to be paid in installments over a period in excess of 5 years and the amount unpaid under the terms of the contract at the time of the filing of a foreclosure complaint under Article XV, including principal and due and unpaid interest, is less than 80% of the original purchase price shall be foreclosed under the Illinois Mortgage Foreclosure Law. This amendatory Act of 1993 is declarative of existing law. (6) When lands or tenements have been conveyed by any grantor
- 735 ILL. COMP. STAT. 5/9-111: (a) As to property subject to the provisions of the "Condominium Property Act", approved June 20, 1963, as amended, when the action is based upon the failure of an owner of a unit therein to pay when due his or her proportionate share of the common expenses of the property, or of any other expenses lawfully agreed upon or the amount of any unpaid fine, and if the court finds that the expenses or fines are due to the plaintiff, the plaintiff shall be entitled to the possession of the whole of the premises claimed, and the court shall enter an eviction order in favor of the plaintiff and judgment for the amount found due by the court including interest and late charges, if any, together with reasonable attorney's fees, if any, and for the plaintiff's costs. The awarding of reasonable attorney's fees shall be pursuant to the standards set forth in subsection (b) of this Section 9-111. The court shall, by order, stay the enforcement of the eviction order for a period of not less than 60 days from the date of the judgment and may stay the enforcement of the order for a period not to exceed 180 days from such date. Any judgment for money or any rent assignment under subsection (b) of Section 9-104.2 is not subject to this stay. The eviction order is not subject to an exemption of homestead under Part 9 of Article XII of this Code. If at any time, either during or after the period of stay, the defendant pays such expenses found due by the court, and costs, and reasonable attorney's

## ERROR — question 1387

- Jurisdiction: Nevada
- Question: Can a landlord evict a tenant for endangering another person? This includes instances when the law allows for eviction of a tenant if: their behavior or the behavior of members of their family adversely affects the health or safety of other tenants, or the landlord or their representatives; the tenant or a guest are a perpetrator of violence; or the presence of a domestic violence offender at the tenant’s premises results in violent disturbances that pose a threat to the safety of other residents.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: NEV. REV. STAT. § 40.251, NEV. REV. STAT. § 40.2512, NEV. REV. STAT. § 40.2514
- Retrieved citations: NV Rev Stat § 40.254 (2021), NV Rev Stat § 118A.515 (2021), NV Rev Stat § 118A.510 (2021), NV Rev Stat § 118B.152 (2021), NV Rev Stat § 40.255 (2021), NV Rev Stat § 118B.200 (2021), NV Rev Stat § 118A.200 (2021), NV Rev Stat § 40.2542 (2021), NV Rev Stat § 118A.345 (2021), NV Rev Stat § 118B.190 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under NRS 118B.200, a landlord may terminate a tenancy in a manufactured home park if the tenant's conduct constitutes a nuisance or violates state law or local ordinances.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- NEV. REV. STAT. § 40.251: 1. A tenant of real property, a recreational vehicle or a mobile home for a term less than life is guilty of an unlawful detainer when having leased:
(a) Real property, except as otherwise provided in this section, or a mobile home for an indefinite time, with monthly or other periodic rent reserved, the tenant continues in possession thereof, in person or by subtenant, without the landlord's consent after the expiration of a notice of:
(1) For tenancies from week to week, at least 7 days;
(2) Except as otherwise provided in subsection 2, for all other periodic tenancies, at least 30 days; or
(3) For tenancies at will, at least 5 days.
(b) A dwelling unit subject to the provisions of chapter 118A of NRS, the tenant continues in possession, in person or by subtenant, without the landlord's consent after expiration of:
(1) The term of the rental agreement or its termination and, except as otherwise provided in subparagraph (2), the expiration of a notice of:
(I) At least 7 days for tenancies from week to week; and
(II) Except as otherwise provided in subsection 2, at least 30 days for all other periodic tenancies; or
(2) A notice of at least 5 days where the tenant has failed to perform the tenant's basic or contractual obligations under chapter 118A of NRS.
(c) A mobile home lot subject to the provisions of chapter 118B of NRS, or a lot for a recreational vehicle in an area of a mobile home park other than an area designated as a recreational vehicle lot pursuant to the provis
- NEV. REV. STAT. § 40.2512: 1. Except as otherwise provided in subsection 2, a tenant of real property or a mobile home for a term less than life is guilty of an unlawful detainer when the tenant continues in possession, in person or by subtenant, after default in the payment of any rent and after a notice in writing, requiring in the alternative the payment of the rent or the surrender of the detained premises, remains uncomplied with for a period of:
(a) Five days for a commercial premise;
(b) Seven judicial days for real property other than a commercial premise; or
(c) Ten days for a mobile home lot,
after service thereof. The notice may be served at any time after the rent becomes due.
2. Except as otherwise provided in NRS 118A.315, the provisions of subsection 1 do not apply to a person who provides to the landlord proof that he or she is a federal worker, tribal worker, state worker or household member of such a worker during a shutdown.
- NEV. REV. STAT. § 40.2514: A tenant of real property or a mobile home for a term less than life is guilty of an unlawful detainer when the tenant:
1. Assigns or sublets the leased premises contrary to the covenants of the lease;
2. Commits or permits waste thereon;
3. Sets up or carries on therein or thereon any unlawful business;
4. Suffers, permits or maintains on or about the premises any nuisance that consists of conduct or an ongoing condition which constitutes an unreasonable obstruction to the free use of property and causes injury and damage to other tenants or occupants of that property or adjacent buildings or structures; or
5. Violates any of the provisions of NRS 453.011 to 453.552, inclusive, except NRS 453.336, therein or thereon,
and remains in possession after service upon the tenant of 3 days' notice to surrender.

## ERROR — question 1456

- Jurisdiction: New York
- Question: Can a landlord evict a tenant for refusal to allow the landlord lawful access to the unit?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.Y. REAL PROP. LAW § 231(1), N.Y. REAL PROP. LAW § 232-C, N.Y. REAL PROP. ACTS § 711(1), N.Y. REAL PROP. ACTS § 711(2), N.Y. REAL PROP. ACTS § 711(5), N.Y. REAL PROP. ACTS. LAW § 753(4)
- Retrieved citations: NY Real Prop Actions L § 744 (2021), NY Real Prop Actions L § 755 (2021), NY Real Prop L § 234 (2021), NY Real Prop L § 223-B (2021), NY Real Prop L § 227-F (2021), NY Real Prop Actions L § 711 (2021), NY Civ Rights L § 92 (2021), NY Real Prop Actions L § 749 (2021), NY Real Prop L § 233 (2021), NY Real Prop L § 223 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: While not explicitly listed as a standalone ground, a landlord may seek to recover possession on any lawful ground not prohibited by statute, such as a breach of lease covenants, as implied by NY Real Prop Actions L § 711 and § 744.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.Y. REAL PROP. LAW § 231(1): 1. Whenever the lessee or occupant other than the owner of any building or premises, shall use or occupy the same, or any part thereof, for any illegal trade, manufacture or other business, the lease or agreement for the letting or occupancy of such building or premises, or any part thereof shall thereupon become void, and the landlord of such lessee or occupant may enter upon the premises so let or occupied.
- N.Y. REAL PROP. LAW § 232-C: In the case of such a holding over by the tenant, the landlord may proceed, in any manner permitted by law, to remove the tenant
- N.Y. REAL PROP. ACTS § 711(1): 1. The tenant continues in possession of any portion of the premises after the expiration of his term, without the permission of the landlord or, in a case where a new lessee is entitled to possession, without the permission of the new lessee.
- N.Y. REAL PROP. ACTS § 711(2): 2. The tenant has defaulted in the payment of rent, pursuant to the agreement under which the premises are held, and a written demand of the rent has been made with at least fourteen days' notice requiring, in the alternative, the payment of the rent, or the possession of the premises, has been served upon him as prescribed in section seven hundred thirty-five of this article.
- N.Y. REAL PROP. ACTS § 711(5): 5. The premises, or any part thereof, are used or occupied as a bawdy-house, or house or place of assignation for lewd persons, or for purposes of prostitution, or for any illegal trade or manufacture, or other illegal business.
- N.Y. REAL PROP. ACTS. LAW § 753(4): 4. In the event that such proceeding is based upon a claim that the tenant or lessee has breached a provision of the lease, the court shall grant a thirty day stay of issuance of the warrant, during which time the respondent may correct such breach.

## ERROR — question 1747

- Jurisdiction: Utah
- Question: Can a landlord evict a tenant if the property is made uninhabitable?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802, UTAH CODE § 78B-6-802
- Retrieved citations: UT Code § 57-16-6 (2021), UT Code § 39-7-113 (2021), UT Code § 78B-6-806 (2021), UT Code § 57-22-3 (2021), UT Code § 78B-6-801 (2021), UT Code § 57-16-15 (2021), UT Code § 78B-6-1111 (2021), UT Code § 57-16-8 (2021), UT Code § 78B-6-811 (2021), UT Code § 78B-6-802 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: The provided statutes do not grant a landlord the right to evict a tenant because the property is uninhabitable; rather, UT Code § 57-22-3 mandates that landlords maintain residential units in a condition fit for human habitation.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- UTAH CODE § 78B-6-802: (a) continues in possession, in person or by subtenant, of the property or any part of the property, after the expiration of the specified term or period for which it is let to the tenant, which specified term or period, whether established by express or implied contract, or whether written or parol, shall be terminated without notice at the expiration of the specified term or period;
- UTAH CODE § 78B-6-802: (d) assigns or sublets the leased premises contrary to the covenants of the lease, or commits or permits waste on the premises after service of a three calendar days' notice to quit;
- UTAH CODE § 78B-6-802: (e) sets up or carries on any unlawful business on or in the premises after service of a three calendar days' notice to quit;
- UTAH CODE § 78B-6-802: (f) suffers, permits, or maintains on or about the premises any nuisance, including nuisance as defined in Section 78B-6-1107 after service of a three calendar days' notice to quit;
- UTAH CODE § 78B-6-802: (g) commits a criminal act on the premises and remains in possession after service of a three calendar days' notice to quit;
- UTAH CODE § 78B-6-802: (h) continues in possession, in person or by subtenant, after a neglect or failure to perform any condition or covenant of the lease or agreement under which the property is held, other than those previously mentioned, and after notice in writing requiring in the alternative the performance of the conditions or covenant or the surrender of the property, served upon the tenant and upon any subtenant in actual occupation of the premises remains uncomplied with for three calendar days after service; or
- UTAH CODE § 78B-6-802: (c) continues in possession, in person or by subtenant, after default in the payment of any rent or other amounts due and after a notice in writing requiring in the alternative the payment of the rent and other amounts due or the surrender of the detained premises, has remained uncomplied with for a period of three business days after service, which notice may be served at any time after the rent becomes due;
- UTAH CODE § 78B-6-802: (i)(i) is a tenant under a bona fide tenancy as described in Section 702 of the Protecting Tenants at Foreclosure Act; and(ii) continues in possession after the effective date of a notice to vacate given in accordance with Section 702 of the Protecting Tenants at Foreclosure Act.

## ERROR — question 1775

- Jurisdiction: Virginia
- Question: Can a landlord evict a tenant for commiting substantial damage to the property?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: VA. CODE § 55.1-1253, VA. CODE § 55.1-1258, VA. CODE § 55.1-1245
- Retrieved citations: VA Code § 55.1-1245 (2021), VA Code § 55.1-1251 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1250 (2021), VA Code § 55.1-1227 (2021), VA Code § 55.1-1400 (2021), VA Code § 55.1-1234 (2021), VA Code § 55.1-1230 (2021), VA Code § 55.1-1416 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under VA Code § 55.1-1245, a landlord may terminate a rental agreement for a material noncompliance with the rental agreement, which includes the tenant's duty not to deliberately or negligently damage the premises under VA Code § 55.1-1227.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VA. CODE § 55.1-1253: A. The landlord or the tenant may terminate a week-to-week tenancy by serving a written notice on the other at least seven days prior to the next rent due date. The landlord or the tenant may terminate a month-to-month tenancy by serving a written notice on the other at least 30 days prior to the next rent due date, unless the rental agreement provides for a different notice period. The landlord and the tenant may agree in writing to an early termination of a rental agreement. In the event that no such agreement is reached, the provisions of § 55.1-1251 shall control.
- VA. CODE § 55.1-1258: C. Notwithstanding subsections A and B, a landlord may terminate the rental agreement pursuant to § 55.1-1253 or 55.1-1410 and bring an action for possession if:1. Violation of the applicable building or housing code was caused primarily by lack of reasonable care by the tenant, an authorized occupant, or a guest or invitee of the tenant;2. The tenant is in default in rent;3. Compliance with the applicable building or housing code requires alteration, remodeling, or demolition that would effectively deprive the tenant of use of the dwelling unit; or4. The tenant is in default of a provision of the rental agreement materially affecting the health and safety of himself or others. The maintenance of the action provided in this section does not release the landlord from liability under § 55.1-1226.D. The landlord may also terminate the rental agreement pursuant to § 55.1-1253 or 55.1-1410 for any other reason not prohibited by law unless the court finds that the reason for the termination was retaliation.
- VA. CODE § 55.1-1245: For a landlord who owns more than four rental dwelling units or more than a 10 percent interest in more than four rental dwelling units, whether individually or through a business entity, in the Commonwealth, if rent is unpaid when due, the landlord shall serve upon the tenant a written notice informing the tenant of the total amount due and owed. The written notice shall also offer the tenant a payment plan under which the tenant shall be required to pay the total amount due and owed in equal monthly installments over a period of the lesser of six months or the time remaining under the rental agreement. The total amount due and owed under a payment plan shall not include any late fees, and no late fees shall be assessed during any time period in which a tenant is making timely payments under a payment plan. This notice shall also inform the tenant that if the tenant fails to either pay the total amount due and owed or enter into the payment plan offered, or an alternative payment arrangement acceptable to the landlord, within 14 days of receiving the written notice from the landlord, the landlord may terminate the rental agreement and proceed to obtain possession of the premises as provided in § 55.1-1251. If the tenant fails to pay in full or enter into a payment plan with the landlord within 14 days of when the notice is served on him, the landlord may terminate the rental agreement and proceed to obtain possession of the premises as provided in § 55.1-1251. If the tenant

## ERROR — question 1901

- Jurisdiction: Arizona
- Question: Must a landlord accept a tenant's attempt to cure for statutory tenant obligations?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: ARIZ. REV. STAT. § 33-1368(A), ARIZ. REV. STAT. § 33-1368(B)
- Retrieved citations: AZ Rev Stat § 33-1371 (2021), AZ Rev Stat § 33-1368 (2021), AZ Rev Stat § 33-1476 (2021), AZ Rev Stat § 33-1491 (2021), AZ Rev Stat § 33-2143 (2021), AZ Rev Stat § 33-1318 (2021), AZ Rev Stat § 33-1321 (2021), AZ Rev Stat § 33-1315 (2021), AZ Rev Stat § 47-2607 (2021), AZ Rev Stat § 33-1413 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under AZ Rev Stat § 33-1371, a landlord is not required to accept a partial payment of rent or other charges.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ARIZ. REV. STAT. § 33-1368(A): However, if the breach is remediable by repair or the payment of damages or otherwise, and the tenant adequately remedies the breach before the date specified in the notice, the rental agreement will not terminate.
- ARIZ. REV. STAT. § 33-1368(B): Before the filing of a special detainer action the rental agreement shall be reinstated if the tenant tenders all past due and unpaid periodic rent and a reasonable late fee set forth in a written rental agreement. After a special detainer action is filed the rental agreement is reinstated only if the tenant pays all past due rent, reasonable late fees set forth in a written rental agreement, attorney fees and court costs. After a judgment has been entered in a special detainer action in favor of the landlord, any reinstatement of the rental agreement is solely in the discretion of the landlord.

## ERROR — question 1965

- Jurisdiction: Florida
- Question: Must a landlord accept a tenant's attempt to cure for nonpayment of rent?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: FLA. STAT. § 83.60, FLA. STAT. § 83.56
- Retrieved citations: FL Stat § 83.56 (2021), FL Stat § 83.60 (2021), FL Stat § 83.202 (2021), FL Stat § 83.20 (2021), FL Stat § 83.232 (2021), FL Stat § 83.575 (2021), FL Stat § 720.3085 (2021), FL Stat § 83.201 (2021), FL Stat § 719.108 (2021), FL Stat § 83.625 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under FL Stat § 83.56(3), if a tenant fails to pay rent when due and the default continues for 3 days after a written demand, the landlord may terminate the rental agreement.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- FLA. STAT. § 83.60: (1)(a) In an action by the landlord for possession of a dwelling unit based upon nonpayment of rent or in an action by the landlord under s. 83.55 seeking to recover unpaid rent, the tenant may defend upon the ground of a material noncompliance with s. 83.51(1), or may raise any other defense, whether legal or equitable, that he or she may have, including the defense of retaliatory conduct in accordance with s. 83.64. The landlord must be given an opportunity to cure a deficiency in a notice or in the pleadings before dismissal of the action.
- FLA. STAT. § 83.56: (b) If such noncompliance is of a nature that the tenant should be given an opportunity to cure it, deliver a written notice to the tenant specifying the noncompliance, including a notice that, if the noncompliance is not corrected within 7 days from the date that the written notice is delivered, the landlord shall terminate the rental agreement by reason thereof. Examples of such noncompliance include, but are not limited to, activities in contravention of the lease or this part such as having or permitting unauthorized pets, guests, or vehicles; parking in an unauthorized manner or permitting such parking; or failing to keep the premises clean and sanitary. If such noncompliance recurs within 12 months after notice, an eviction action may commence without delivering a subsequent notice pursuant to paragraph (a) or this paragraph. The notice shall be in substantially the following form:You are hereby notified that (cite the noncompliance) . Demand is hereby made that you remedy the noncompliance within 7 days of receipt of this notice or your lease shall be deemed terminated and you shall vacate the premises upon such termination. If this same conduct or conduct of a similar nature is repeated within 12 months, your tenancy is subject to termination without further warning and without your being given an opportunity to cure the noncompliance.

## ERROR — question 2283

- Jurisdiction: Alaska
- Question: Are attorney fees available to a tenant who is unlawfully evicted?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALASKA STAT. § 34.03.310(B), ALASKA STAT. § 34.03.210
- Retrieved citations: AK Stat § 34.03.300 (2021), AK Stat § 34.03.210 (2021), AK Stat § 09.60.010 (2021), AK Stat § 34.03.180 (2021), AK Stat § 34.03.225 (2021), AK Stat § 34.03.350 (2021), AK Stat § 45.50.537 (2021), AK Stat § 34.03.140 (2021), AK Stat § 25.20.140 (2021), AK Stat § 45.50.576 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under AK Stat § 34.03.350, attorney fees are allowed to the prevailing party in any proceeding arising out of the landlord-tenant chapter or a rental agreement.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALASKA STAT. § 34.03.310(B): (b) If the landlord acts in violation of (a) of this section, the tenant is entitled to the remedies provided in AS 34.03.210 and has a defense in an action against the tenant for possession.
- ALASKA STAT. § 34.03.210: If the landlord unlawfully removes or excludes the tenant from the premises or wilfully diminishes services to the tenant by interrupting or causing the interruption of electric, gas, water, sanitary, or other essential service to the tenant, the tenant may recover possession or terminate the rental agreement and, in either case, recover an amount not to exceed one and one-half times the actual damages. If the rental agreement is terminated, the landlord shall return all prepaid rent and security deposits recoverable by the tenant under AS 34.03.070.

## ERROR — question 2311

- Jurisdiction: Delaware
- Question: Is injunctive relief available to a tenant who is unlawfully evicted?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: DEL. CODE TIT. 25, § 5116, DEL. CODE TIT. 25, § 5313
- Retrieved citations: 6 DE Code § 2523. (2021), 10 DE Code § 7126. (2021), 21 DE Code § 6317. (2021), 7 DE Code § 6093. (2021), 6 DE Code § 2507E. (2021), 25 DE Code § 5511. (2021), 25 DE Code § 7112. (2021), 3 DE Code § 2280. (2021), 10 DE Code § 6201. (2021), 6 DE Code § 3303A. (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under 6 DE Code § 2523, the Court of Chancery may grant injunctions to prevent unlawful activities or to restore property to a person in interest.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- DEL. CODE TIT. 25, § 5116: (c) In the event of discrimination under this section, the tenant may recover damages sustained as a result of the landlord's action, including, but not limited to, reasonable expenditures necessary to obtain adequate substitute housing.
- DEL. CODE TIT. 25, § 5313: If removed from the premises or excluded therefrom by the landlord or the landlord's agent, except under color of a valid court order authorizing such removal or exclusion, the tenant may recover possession or terminate the rental agreement. The tenant may also recover treble the damages sustained or an amount equal to 3 times the per diem rent for the period of time the tenant was excluded from the unit, whichever is greater, and the costs of the suit excluding attorneys' fees.

## ERROR — question 2435

- Jurisdiction: New Jersey
- Question: Are fines assessed to landlords for unlawfully evicting a tenant?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.J. STAT 2A:18-61.6
- Retrieved citations: NJ Rev Stat § 22A:2-51a (2021), NJ Rev Stat § 52:27D-287.9 (2021), NJ Rev Stat § 2A:18-59.1 (2021), NJ Rev Stat § 52:27D-287.7 (2021), NJ Rev Stat § 2A:18-61.1g (2021), NJ Rev Stat § 2A:18-61.6 (2021), NJ Rev Stat § 2A:42-10.10 (2021), NJ Rev Stat § 2A:50-70 (2021), NJ Rev Stat § 52:27D-287.10 (2021), NJ Rev Stat § 2A:18-61.11 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under NJ Rev Stat § 2A:18-61.6(c), an owner who fails to advise a prospective owner of certain eviction notices is liable to a civil penalty of not less than $2,500.00 or more than $10,000.00 for each offense.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.J. STAT 2A:18-61.6: a. Where a tenant vacates the premises after being given a notice alleging the owner seeks to personally occupy the premises under subsection l. of section 2 of P.L. 1974, c. 49 (C. 2A:18-61.1) and the owner thereafter arbitrarily fails to personally occupy the premises for a total of at least six months, or arbitrarily fails to execute the contract for sale, but instead permits personal occupancy of the premises by another tenant or instead permits registration of conversion of the premises by the Department of Community Affairs pursuant to "The Planned Real Estate Development Full Disclosure Act," P.L. 1977, c. 419 (C. 45:22A-21 et seq.), such owner shall be liable to the former tenant in a civil action for three times the damages plus the tenant's attorney fees and costs. b. If an owner purchases the premises pursuant to a contract requiring the tenant to vacate in accordance with subsection l. of section 2 of P.L. 1974, c. 49 (C. 2A:18-61.1) and thereafter arbitrarily fails to personally occupy the premises for a total of at least six months, but instead permits personal occupancy of the premises by another tenant or instead permits registration of conversion of the premises by the Department of Community Affairs pursuant to P.L. 1977, c. 419 (C. 45:22A-21 et seq.), such owner-purchaser shall be liable to the former tenant in a civil action for three times the damages plus the tenant's attorney fees and costs. c. If a tenant vacates a dwelling unit after notice has been g

## ERROR — question 2523

- Jurisdiction: Virginia
- Question: Are attorney fees available to a tenant who is unlawfully evicted?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: VA. CODE § 55.1-1210
- Retrieved citations: VA Code § 55.1-1250 (2021), VA Code § 8.01-470 (2021), VA Code § 55.1-1251 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1400 (2021), VA Code § 55.1-1262 (2021), VA Code § 8.01-471 (2021), VA Code § 8.01-126 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: The provided statutes only describe the landlord's right to recover attorney fees under VA Code § 55.1-1251 and § 8.01-126, but do not grant attorney fees to a tenant in an unlawful eviction.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VA. CODE § 55.1-1210: If the landlord makes an unlawful entry or a lawful entry in an unreasonable manner or makes repeated demands for entry that is otherwise lawful but that have the effect of unreasonably harassing the tenant, the tenant may obtain injunctive relief to prevent the recurrence of the conduct, or terminate the rental agreement. In either case, the tenant may recover actual damages and reasonable attorney fees.

## ERROR — question 2604

- Jurisdiction: California
- Question: Is it unlawful to evict a tenant based on "creed" or "religious creed"?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: CAL. CIVIL PROCEDURE CODE § 1161.4(A), CAL. GOVERNMENT CODE § 12955(A), CAL. CIVIL PROCEDURE CODE § 1161.3(A)-(B), CAL. CIVIL CODE § 1946.8(B)-(D)
- Retrieved citations: CA Civ Code § 3485 (2021), CA Health & Safety Code § 51066 (2021), CA Health & Safety Code § 17031.5 (2021), CA Civ Code § 1940.2 (2021), CA Civ Pro Code § 1179.03 (2021), CA Civ Code § 3486 (2021), CA Civ Pro Code § 1161b (2021), CA Health & Safety Code § 17031.6 (2021), CA Civ Pro Code § 1179.05 (2021), CA Govt Code § 12955 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under CA Govt Code § 12955(a), it is unlawful for a housing accommodation owner to discriminate against or harass any person because of their religion.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- CAL. CIVIL PROCEDURE CODE § 1161.4(A): (a) A landlord shall not cause a tenant or occupant to quit involuntarily or bring an action to recover possession because of the immigration or citizenship status of a tenant, occupant, or other person known to the landlord to be associated with a tenant or occupant, unless the landlord is complying with any legal obligation under any federal government program that provides for rent limitations or rental assistance to a qualified tenant.
- CAL. GOVERNMENT CODE § 12955(A): (a) For the owner of any housing accommodation to discriminate against or harass any person because of the race, color, religion, sex, gender, gender identity, gender expression, sexual orientation, marital status, national origin, ancestry, familial status, source of income, disability, veteran or military status, or genetic information of that person.
- CAL. CIVIL PROCEDURE CODE § 1161.3(A)-(B): (a) Except as provided in subdivision (b), a landlord shall not terminate a tenancy or fail to renew a tenancy based upon an act or acts against a tenant or a tenant's household member that constitute domestic violence as defined in Section 6211 of the Family Code, sexual assault as defined in Section 1219, stalking as defined in Section 1708.7 of the Civil Code or Section 646.9 of the Penal Code, human trafficking as defined in Section 236.1 of the Penal Code, or abuse of an elder or a dependent adult as defined in Section 15610.07 of the Welfare and Institutions Code, if both of the following apply:(1) The act or acts of domestic violence, sexual assault, stalking, human trafficking, or abuse of an elder or a dependent adult have been documented by one of the following:(A) A temporary restraining order, emergency protective order, or protective order lawfully issued within the last 180 days pursuant to Section 527.6, Part 3 (commencing with Section 6240), Part 4 (commencing with Section 6300), or Part 5 (commencing with Section 6400) of Division 10 of the Family Code, Section 136.2 of the Penal Code, or Section 213.5 or 15657.03 of the Welfare and Institutions Code that protects the tenant or household member from domestic violence, sexual assault, stalking, human trafficking, or abuse of an elder or a dependent adult.(B) A copy of a written report, written within the last 180 days, by a peace officer employed by a state or local law enforcement agency acting in his or her
- CAL. CIVIL CODE § 1946.8(B)-(D): (b) Any provision in a rental or lease agreement for a dwelling unit that prohibits or limits, or threatens to prohibit or limit, a tenant's, resident's, or other person's right to summon law enforcement assistance or emergency assistance as, or on behalf of, a victim of abuse, a victim of crime, or an individual in an emergency, if the tenant, resident, or other person believes that the law enforcement assistance or emergency assistance is necessary to prevent or address the perpetration, escalation, or exacerbation of the abuse, crime, or emergency, shall be void as contrary to public policy.(c) A landlord shall not impose, or threaten to impose, penalties on a tenant or resident who exercises the tenant's or resident's right to summon law enforcement assistance or emergency assistance as, or on behalf of, a victim of abuse, a victim of crime, or an individual in an emergency, based on the person's belief that the assistance is necessary, as described in subdivision (b). A landlord shall not impose, or threaten to impose, penalties on a tenant or resident as a consequence of a person who is not a resident or tenant summoning law enforcement assistance or emergency assistance on the tenant's, resident's, or other person's behalf, based on the person's belief that the assistance is necessary.(d) Documentation is not required to establish belief for purposes of subdivision (b) or (c), but belief may be established by documents such as those described in Section 1161.3 of the C

## ERROR — question 2655

- Jurisdiction: Delaware
- Question: Is it unlawful to evict a tenant because of their immigration status?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: DEL. CODE TIT. 25, § 5316, DEL. CODE TIT. 25, § 5116
- Retrieved citations: 25 DE Code § 5116. (2021), 25 DE Code § 7019. (2021), 25 DE Code § 5516. (2021), 6 DE Code § 4603. (2021), 25 DE Code § 7008. (2021), 25 DE Code § 5316. (2021), 25 DE Code § 5310. (2021), 6 DE Code § 4607. (2021), 6 DE Code § 2507E. (2021), 16 DE Code § 4905A. (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under 6 DE Code § 4603(b)(1), it is unlawful to discriminate in the rental of a dwelling based on national origin, which encompasses immigration status.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- DEL. CODE TIT. 25, § 5316: (a) A landlord may not pursue any action for summary possession, demand any increase in rent, decrease any services, or otherwise cause any tenant to quit a rental unit where said tenant is a victim of domestic abuse, sexual offenses, or stalking, and where said tenant has obtained or has sought assistance for domestic abuse, sexual offenses, or stalking from any court, police, medical emergency, domestic violence, or sexual offenses program or service.
- DEL. CODE TIT. 25, § 5116: (a) No person, being an owner or agent of any real estate, house, apartment or other premises, shall refuse or decline to rent, subrent, sublease, assign or cancel any existing rental agreement to or of any tenant or any person by reason of race, creed, religion, marital status, color, sex, sexual orientation, gender identity, national origin, disability, age, source of income, or occupation or because the tenant or person has a child or children in the family.

## ERROR — question 3287

- Jurisdiction: Washington
- Question: Is it unlawful to evict a tenant based on military or veteran status?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: WASH. REV. CODE § 49.60.222, WASH. REV. CODE § 49.60.222, WASH. REV. CODE § 59.18.580
- Retrieved citations: WA Rev Code § 59.18.580 (2021), WA Rev Code § 59.18.640 (2021), WA Rev Code § 59.18.352 (2021), WA Rev Code § 59.18.625 (2021), WA Rev Code § 59.18.660 (2021), WA Rev Code § 59.18.250 (2021), WA Rev Code § 59.18.630 (2021), WA Rev Code § 59.18.620 (2021), WA Rev Code § 59.20.080 (2021), WA Rev Code § 59.18.057 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: The provided Washington statutes do not list military or veteran status as a prohibited basis for eviction, unlike the protections for victims of domestic violence or sexual assault under RCW 59.18.580.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- WASH. REV. CODE § 49.60.222: (1) It is an unfair practice for any person, whether acting for himself, herself, or another, because of sex, marital status, sexual orientation, race, creed, color, national origin, citizenship or immigration status, families with children status, honorably discharged veteran or military status, the presence of any sensory, mental, or physical disability, or the use of a trained dog guide or service animal by a person with a disability:
- WASH. REV. CODE § 49.60.222: (f) To discriminate in the sale or rental, or to otherwise make unavailable or deny a dwelling, to any person; or to a person residing in or intending to reside in that dwelling after it is sold, rented, or made available; or to any person associated with the person buying or renting;
- WASH. REV. CODE § 59.18.580: (1) A tenant screening service provider may not (a) disclose a tenant's, applicant's, or household member's status as a victim of domestic violence, sexual assault, or stalking, or (b) knowingly disclose that a tenant, applicant, or household member has previously terminated a rental agreement under RCW 59.18.575.
(2) A landlord may not terminate a tenancy, fail to renew a tenancy, or refuse to enter into a rental agreement based on the tenant's or applicant's or a household member's status as a victim of domestic violence, sexual assault, or stalking, or based on the tenant or applicant having terminated a rental agreement under RCW 59.18.575.
(3) A landlord who refuses to enter into a rental agreement in violation of subsection (2) of this section may be liable to the tenant or applicant in a civil action for damages sustained by the tenant or applicant. The prevailing party may also recover court costs and reasonable attorneys' fees.
(4) It is a defense to an unlawful detainer action under chapter 59.12 RCW that the action to remove the tenant and recover possession of the premises is in violation of subsection (2) of this section.
(5) This section does not prohibit adverse housing decisions based upon other lawful factors within the landlord's knowledge or prohibit volunteer disclosure by an applicant of any victim circumstances.

## ERROR — question 3414

- Jurisdiction: Vermont
- Question: When a landlord wants to sell a property occupied by a tenant, does the law require longer than the standard notice period?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: VT. STAT. TIT. 9, §4467, VT. STAT. TIT. 9, §4467, VT. STAT. TIT. 27 § 1333
- Retrieved citations: 9 V.S.A. § 4462, 9 V.S.A. § 4467, 9 V.S.A. § 4465, 12 V.S.A. § 4854a, 9 V.S.A. § 4461, 9 V.S.A. § 4451, 9 V.S.A. § 4456, 12 V.S.A. § 4932, 27 V.S.A. § 1333, 9 V.S.A. § 4463
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under 9 V.S.A. § 4467(d), in the absence of a written rental agreement, a landlord who has contracted to sell the building may terminate a tenancy by providing at least 30 days' actual notice.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VT. STAT. TIT. 9, §4467: (d) Termination of rental agreement when property is sold. In the absence of a written rental agreement a landlord who has contracted to sell the building may terminate a tenancy by providing actual notice to the tenant of the date on which the tenancy will terminate, which shall be at least 30 days after the date of the actual notice.
- VT. STAT. TIT. 9, §4467: (g) If the building is being converted to condominiums, notice shall be given in accordance with 27 V.S.A. chapter 15, subchapter 2.
- VT. STAT. TIT. 27 § 1333: (a) If the building to be converted consists of more than five dwelling units or if the building to be converted is part of an apartment complex or is one building in a group of buildings which are contiguous or which share common areas, the landlord shall give to each tenant the following minimum written notice to vacate or purchase the unit: two years to tenants who are elders or have a disability; one year to low-income tenant households; six months to all other tenants.(b) If the building to be converted consists of five or fewer dwelling units, the landlord shall give to each tenant the following minimum written notice to vacate or purchase the unit: one year to tenants who are elders or have a disability; six months to low-income tenant households; three months to all other tenants. A landlord may not circumvent the longer notice requirements by converting a building consisting of five or fewer dwelling units if the conversion is part of a plan to convert more than five dwelling units.(c) The notice shall state that the building is to be converted to a common interest community. It shall set forth generally the rights of tenants under this subchapter, and shall be given by certified mail, return receipt requested, at the address of the unit or any other mailing address provided by the tenant. Failure to give notice as required by this section is a defense to an action for possession.(d) During the notice period, a tenant may not be required to vacate except for a reason

## ERROR — question 3701

- Jurisdiction: Michigan
- Question: Does the law require landlords to provide information on how to cure when giving tenants notice to vacate the property?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: MICH. COMP. LAWS § 600.5716
- Retrieved citations: MI Comp L § 600.5714 (2021), MI Comp L § 554.633 (2021), MI Comp L § 554.134 (2021), MI Comp L § 600.5775 (2021), MI Comp L § 600.5720 (2021), MI Comp L § 554.601b (2021), MI Comp L § 559.212 (2021), MI Comp L § 554.613 (2021), MI Comp L § 554.636 (2021), MI Comp L § 600.5741 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: The provided Michigan statutes outline various grounds and timeframes for notices to quit or demands for possession, but they do not mandate that a landlord include information on how to cure the violation within those notices.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- MICH. COMP. LAWS § 600.5716: A demand for possession or payment shall be in writing, addressed to the person in possession and shall give the address or other brief description of the premises. The reasons for the demand and the time to take remedial action shall be clearly stated. When nonpayment of rent or other sums due under the lease is claimed, the amount due at the time of the demand shall be stated. The demand shall be dated and signed by the person entitled to possession, his attorney or agent.

## ERROR — question 3789

- Jurisdiction: Oregon
- Question: Does the law require landlords to provide the date the rental agreement will terminate when giving tenants notice to vacate the property?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: OR. REV. STAT. § 90.392, OR. REV. STAT. § 90.394
- Retrieved citations: OR Rev Stat § 90.620 (2021), OR Rev Stat § 90.220 (2021), OR Rev Stat § 90.632 (2021), OR Rev Stat § 90.230 (2021), OR Rev Stat § 90.367 (2021), OR Rev Stat § 86.771 (2021), OR Rev Stat § 90.427 (2021), OR Rev Stat § 90.545 (2021), OR Rev Stat § 90.630 (2021), OR Rev Stat § 90.380 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: ORS 90.630(3)(a) requires that a notice for termination of a manufactured dwelling or floating home tenancy state that the tenancy will terminate on a designated termination date.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- OR. REV. STAT. § 90.392: (3)The notice must:(a)Specify the acts and omissions constituting the violation;(b)Except as provided in subsection (5)(a) of this section, state that the rental agreement will terminate upon a designated date not less than 30 days after delivery of the notice; and(c)If the tenant can cure the violation as provided in subsection (4) of this section, state that the violation can be cured, describe at least one possible remedy to cure the violation and designate the date by which the tenant must cure the violation.
- OR. REV. STAT. § 90.394: (3) The notice described in this section must also specify the amount of rent that must be paid and the date and time by which the tenant must pay the rent to cure the nonpayment of rent.

## ERROR — question 3816

- Jurisdiction: Tennessee
- Question: Does the law require landlords to provide the date the rental agreement will terminate when giving tenants notice to vacate the property?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: TENN. CODE § 66-28-517
- Retrieved citations: TN Code § 66-7-109 (2021), TN Code § 66-28-517 (2021), TN Code § 66-28-512 (2021), TN Code § 66-28-503 (2021), TN Code § 66-28-505 (2021), TN Code § 66-28-405 (2021), TN Code § 66-28-507 (2021), TN Code § 66-28-301 (2021), TN Code § 66-7-107 (2021), TN Code § 66-28-504 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under TN Code § 66-7-109, a landlord providing notice for a recurring breach must specify the date of termination of the rental agreement.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- TENN. CODE § 66-28-517: (b) The notice required by this section shall specifically detail the violation which has been committed and shall be effective only from the date of receipt of the notice by the tenant.

## ERROR — question 4283

- Jurisdiction: Montana
- Question: Are eviction cases first heard in state court?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: MONT. CODE § 70-24-103, MONT. CODE § 3-11-102, MONT. CODE § 3-10-302, MONT. CODE § 3-6-103, MONT. CODE § 3-5-302
- Retrieved citations: MT Code § 3-10-302 (2021), MT Code § 70-27-205 (2021), MT Code § 25-31-101 (2021), MT Code § 25-31-205 (2021), MT Code § 70-27-101 (2021), MT Code § 70-27-102 (2021), MT Code § 70-27-108 (2021), MT Code § 70-27-208 (2021), MT Code § 70-27-105 (2021), MT Code § 70-33-427 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under MT Code § 70-27-101(2), the district court has jurisdiction over these proceedings, but justices' courts have concurrent jurisdiction.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- MONT. CODE § 70-24-103: (3) "Court" means the appropriate district court, small claims court, justice's court, or city court.
- MONT. CODE § 3-11-102: (1) The city court has concurrent jurisdiction with the justice's court of all misdemeanors and proceedings mentioned and provided for under chapter 10, part 3, of this title.(2) Applications for search warrants and complaints charging the commission of a felony may be filed in the city court. When they are filed, the city judge has the same jurisdiction and responsibility as a justice of the peace, including the holding of a preliminary hearing. The city attorney may file an application for a search warrant or a complaint charging the commission of a felony when the offense was committed within the city limits. The county attorney, however, must handle any action after a defendant is bound over to district court.
- MONT. CODE § 3-10-302: The justices' courts have concurrent jurisdiction with the district courts within their respective counties in actions of forcible entry, unlawful detainer, and rent deposits and in actions brought under Title 70, chapters 24, 25, and 33.
- MONT. CODE § 3-6-103: (1) The municipal court has jurisdiction coordinate and coextensive with the justices' courts of the county where the city is located and has exclusive original jurisdiction of all civil and criminal actions and proceedings provided for in 3-11-103.(2) Municipal courts have concurrent jurisdiction with the district court in actions arising under Title 70, chapters 24 through 27.(3) Applications for search warrants and complaints charging the commission of a felony may be filed in municipal court. The municipal court judge has the same jurisdiction and responsibility as a justice of the peace, including holding preliminary hearings. The city attorney may initiate proceedings charging a felony if the offense was committed within the city limits, but the county attorney shall take charge of the action if an information is filed in district court.
- MONT. CODE § 3-5-302: (1) The district court has original jurisdiction in:(a) all criminal cases amounting to felony;(b) all civil and probate matters;(c) all cases at law and in equity;(d) all cases of misdemeanor not otherwise provided for; and(e) all special actions and proceedings that are not otherwise provided for.(2) The district court has concurrent original jurisdiction with the justice's court in the following criminal cases amounting to misdemeanor:(a) misdemeanors arising at the same time as and out of the same transaction as a felony or misdemeanor offense charged in district court;(b) misdemeanors resulting from the reduction of a felony or misdemeanor offense charged in the district court; and(c) misdemeanors resulting from a finding of a lesser included offense in a felony or misdemeanor case tried in district court.(3) The district court has exclusive original jurisdiction in all civil actions that might result in a judgment against the state for the payment of money.(4) The district court has the power of naturalization and of issuing papers for naturalization in all cases where it is authorized to do so by the laws of the United States.(5) The district court and its judges have power to issue, hear, and determine writs of mandamus, quo warranto, certiorari, prohibition, and injunction, other original remedial writs, and all writs of habeas corpus on petition by or on behalf of any person held in actual custody in their respective districts. Injunctions and writs of prohibition a

## ERROR — question 4414

- Jurisdiction: Ohio
- Question: Are eviction cases first heard in court of common pleas?
- Gold answer: Yes
- Predicted answer: No
- Gold citations: OHIO REV. CODE § 1923.01
- Retrieved citations: Ohio Rev Code § 1901.18 (2021), Ohio Rev Code § 1901.183 (2021), Ohio Rev Code § 2101.38 (2021), Ohio Rev Code § 1901.22 (2021), Ohio Rev Code § 5321.15 (2021), Ohio Rev Code § 1901.185 (2021), Ohio Rev Code § 2305.01 (2021), Ohio Rev Code § 1907.031 (2021), Ohio Rev Code § 4926.43 (2021), Ohio Rev Code § 2101.24 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: Under Ohio Rev Code § 1901.18, municipal courts have original jurisdiction in actions of forcible entry and detainer.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- OHIO REV. CODE § 1923.01: (A) As provided in this chapter, any judge of a county or municipal court or a court of common pleas, within the judge's proper area of jurisdiction, may inquire about persons who make unlawful and forcible entry into lands or tenements and detain them, and about persons who make a lawful and peaceable entry into lands or tenements and hold them unlawfully and by force. If, upon the inquiry, it is found that an unlawful and forcible entry has been made and the lands or tenements are detained, or that, after a lawful entry, lands or tenements are held unlawfully and by force, a judge shall cause the plaintiff in an action under this chapter to have restitution of the lands or tenements.

## ERROR — question 4759

- Jurisdiction: Georgia
- Question: Primary methods of service are defined as those methods that must be attempted before a secondary method is permitted. Is personal service and mail a primary method of service for eviction actions?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: GA. CODE § 44-7-51(A)
- Retrieved citations: GA Code § 44-7-51 (2021), GA Code § 18-4-8 (2021), GA Code § 9-11-4 (2021), GA Code § 9-11-5 (2021), GA Code § 18-3-14 (2021), GA Code § 36-74-49 (2021), GA Code § 36-74-29 (2021), GA Code § 44-7-50 (2021), GA Code § 9-10-94 (2021), GA Code § 15-10-43 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under GA Code § 44-7-51, personal service is the first method required, and if the sheriff is unable to serve the defendant personally, service may then be achieved by posting and mailing.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- GA. CODE § 44-7-51(A): A copy of the summons and a copy of the affidavit shall be personally served upon the defendant.

## ERROR — question 4807

- Jurisdiction: Illinois
- Question: Primary methods of service are defined as those methods that must be attempted before a secondary method is permitted. Is personal service and mail a primary method of service for eviction actions?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: 735 ILL. COMP. STAT. 5/9-107
- Retrieved citations: 735 ILCS 5/3-113, 735 ILCS 5/9-107, 735 ILCS 5/9-211, 735 ILCS 5/2-203.1, 735 ILCS 5/9-107.5, 735 ILCS 5/3-105, 65 ILCS 5/11-31-2.1, 735 ILCS 5/12-813, 735 ILCS 5/2-209, 735 ILCS 5/3-103
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under 735 ILCS 5/9-107, a plaintiff must be unable to obtain personal service before they may utilize constructive service methods such as posting and mailing notices.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- 735 ILL. COMP. STAT. 5/9-107: If the plaintiff, his or her agent, or attorney files an eviction action, with or without joinder of a claim for rent in the complaint, and is unable to obtain personal service on the defendant or unknown occupant and a summons duly issued in such action is returned without service stating that service can not be obtained, then the plaintiff, his or her agent or attorney may file an affidavit stating that the defendant or unknown occupant is not a resident of this State, or has departed from this State, or on due inquiry cannot be found, or is concealed within this State so that process cannot be served upon him or her, and also stating the place of residence of the defendant or unknown occupant, if known, or if not known, that upon diligent inquiry the affiant has not been able to ascertain the defendant's or unknown occupant's place of residence, then in all such eviction cases whether or not a claim for rent is joined with the complaint for possession, the defendant or unknown occupant may be notified by posting and mailing of notices; or by publication and mailing, as provided for in Section 2-206 of this Act. However, in cases where the defendant or unknown occupant is notified by posting and mailing of notices or by publication and mailing, and the defendant or unknown occupant does not appear generally, the court may rule only on the portion of the complaint which seeks an eviction order, and the court shall not enter judgment as to any rent claim joined in the complai

## ERROR — question 5375

- Jurisdiction: Delaware
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is posting a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: DEL CODE TIT. 25 § 5706, DEL CODE TIT. 25 § 5706
- Retrieved citations: 10 DE Code § 7108. (2021), 25 DE Code § 5113. (2021), 10 DE Code § 9524. (2021), 25 DE Code § 6718. (2021), 10 DE Code § 1065. (2021), 10 DE Code § 6106. (2021), 10 DE Code § 8803. (2021), 25 DE Code § 5706. (2021), 25 DE Code § 7015. (2021), 31 DE Code § 4713. (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under 25 DE Code § 5706(c)(1), if personal service cannot be made after a reasonable effort, service may be made by affixing a copy of the notice and complaint upon a conspicuous part of the rental unit.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- DEL CODE TIT. 25 § 5706: (b) If service cannot be made in such manner, it shall be made by leaving a copy of the notice and complaint personally with a person of suitable age and discretion who resides or is employed in the rental unit.
- DEL CODE TIT. 25 § 5706: (c) If no such person can be found after a reasonable effort, service may be made:(1) Upon a natural person by affixing a copy of the notice and complaint upon a conspicuous part of the rental unit within 1 day thereafter, and by sending by either certified mail or first class mail with certificate of mailing, using United States Postal Service Form 3817 or its successor, an additional copy of each document to the rental unit and to any other address known to the person seeking possession as reasonably chosen to give actual notice to the defendant; or(2) If defendant is an artificial entity, pursuant to Supreme Court Rule 57, by sending by certified mail or by sending by first class mail with certificate of mailing, using United States Postal Service Form 3817 or its successor, within 1 day after affixation, additional copies of each document to the rental unit and to the principal place of business of such defendant, if known, or to any other place known to the party seeking possession as reasonably chosen to effect actual notice.

## ERROR — question 5476

- Jurisdiction: Indiana
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is certified mail a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: IND. CODE § 32-30-8-8(A)
- Retrieved citations: IN Code § 32-30-8-8 (2021), IN Code § 32-31-8.5-5 (2021), IN Code § 35-45-5-4.5 (2021), IN Code § 32-31-8-6 (2021), IN Code § 32-31-1-19 (2021), IN Code § 36-7-4-1109 (2021), IN Code § 22-8-1.1-20.1 (2021), IN Code § 32-31-7-7 (2021), IN Code § 36-7-11.3-56 (2021), IN Code § 32-31-4-2 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under IN Code § 32-30-8-8, if personal service cannot be had after due diligence, a copy of the complaint may be mailed to the defendant by certified mail, restricted delivery, return receipt requested.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- IND. CODE § 32-30-8-8(A): (a) If the defendant has not been personally served with process despite the exercise of due diligence, the person initiating an action under this chapter, not more than twenty (20) days after the filing of a complaint and the filing of an affidavit that personal service on the defendant cannot be had after due diligence, may cause a copy of the complaint to be mailed to the defendant by certified mail, restricted delivery, return receipt to the clerk of court requested. Service is considered completed when the following are filed with the court:(1) Proof of the mailing.(2) An affidavit that a copy of the complaint has been posted on the property alleged to be a nuisance.

## ERROR — question 5691

- Jurisdiction: Nevada
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is publication and mail used a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: NEV. REV. STAT. § 40.280
- Retrieved citations: NV Rev Stat § 40.100 (2021), NV Rev Stat § 21.130 (2021), NV Rev Stat § 315.051 (2021), NV Rev Stat § 680A.260 (2021), NV Rev Stat § 107.087 (2021), NV Rev Stat § 361.670 (2021), NV Rev Stat § 14.030 (2021), NV Rev Stat § 40.280 (2021), NV Rev Stat § 14.040 (2021), NV Rev Stat § 75.160 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under NRS 40.280(1)(c) and (2)(c), if a tenant or occupant cannot be found, service may be accomplished by posting a copy in a conspicuous place and mailing a copy to the person at the premises.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- NEV. REV. STAT. § 40.280: 1. Except as otherwise provided in NRS 40.253 and 40.2542, the notices required by NRS 40.251 to 40.260, inclusive, must be served by the sheriff, a constable, a person who is licensed as a process server pursuant to chapter 648 of NRS or the agent of an attorney licensed to practice in this State:(a) By delivering a copy to the tenant personally.(b) If the tenant is absent from the tenant's place of residence or from the tenant's usual place of business, by leaving a copy with a person of suitable age and discretion at either place and mailing a copy to the tenant at the tenant's place of residence or place of business.(c) If the place of residence or business cannot be ascertained, or a person of suitable age or discretion cannot be found there, by posting a copy in a conspicuous place on the leased property, delivering a copy to a person there residing, if the person can be found, and mailing a copy to the tenant at the place where the leased property is situated.

## ERROR — question 5738

- Jurisdiction: New York
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is personal service to a suitable person other than defendant and mail a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.Y. REAL PROP. ACTS LAW § 735(1)
- Retrieved citations: NY CPLR § 308 (2021), NY Real Prop Actions L § 735 (2021), NY Real Prop Actions L § 1303 (2021), NY Ins L § 1213 (2021), NY CPLR § 2103 (2021), NY Nav L § 74 (2021), NY Gen Bus L § 250 (2021), NY CPLR § 312-A (2021), NY Veh & Traf L § 253 (2021), NY Pks, Rec & Hist Pres L § 25.27 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under NY Real Prop Actions L § 735(1), service may be made by delivering the notice to a person of suitable age and discretion at the property and then mailing a copy to the respondent.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.Y. REAL PROP. ACTS LAW § 735(1): 1. Service of the notice of petition and petition shall be made by personally delivering them to the respondent; or by delivering to and leaving personally with a person of suitable age and discretion who resides or is employed at the property sought to be recovered, a copy of the notice of petition and petition, if upon reasonable application admittance can be obtained and such person found who will receive it; or if admittance cannot be obtained and such person found, by affixing a copy of the notice and petition upon a conspicuous part of the property sought to be recovered or placing a copy under the entrance door of such premises; and in addition, within one day after such delivering to such suitable person or such affixing or placement, by mailing to the respondent both by registered or certified mail and by regular first class mail,

## ERROR — question 5740

- Jurisdiction: New York
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Are posting and personal service to suitable person other than defendant and mail permitted secondary methods of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.Y. REAL PROP. ACTS LAW § 735(1)
- Retrieved citations: NY CPLR § 308 (2021), NY CPLR § 310 (2021), NY Real Prop Actions L § 735 (2021), NY CPLR § 3215 (2021), NY Gen Bus L § 89-CC (2021), NY Ins L § 1213 (2021), NY Real Prop Actions L § 1303 (2021), NY Veh & Traf L § 253 (2021), NY Real Prop Tax L § 1125 (2021), NY Second Class Cities L § 92 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under NY Real Prop Actions L § 735, if personal delivery is not possible, service may be made by leaving the papers with a person of suitable age and discretion or by affixing them to a conspicuous part of the property, provided they are also mailed to the respondent.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.Y. REAL PROP. ACTS LAW § 735(1): 1. Service of the notice of petition and petition shall be made by personally delivering them to the respondent; or by delivering to and leaving personally with a person of suitable age and discretion who resides or is employed at the property sought to be recovered, a copy of the notice of petition and petition, if upon reasonable application admittance can be obtained and such person found who will receive it; or if admittance cannot be obtained and such person found, by affixing a copy of the notice and petition upon a conspicuous part of the property sought to be recovered or placing a copy under the entrance door of such premises; and in addition, within one day after such delivering to such suitable person or such affixing or placement, by mailing to the respondent both by registered or certified mail and by regular first class mail,

## ERROR — question 5795

- Jurisdiction: Ohio
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is posting a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: OHIO REV. CODE § 1923.06
- Retrieved citations: Ohio Rev Code § 1923.06 (2021), Ohio Rev Code § 1923.04 (2021), Ohio Rev Code § 4301.03 (2021), Ohio Rev Code § 4798.01 (2021), Ohio Rev Code § 3745.13 (2021), Ohio Rev Code § 323.69 (2021), Ohio Rev Code § 3902.13 (2021), Ohio Rev Code § 121.93 (2021), Ohio Rev Code § 4734.48 (2021), Ohio Rev Code § 3734.77 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under Ohio Rev Code § 1923.06(D)(2)(c), posting a copy in a conspicuous place on the subject premises is a permitted method of service if the person cannot be located or served via other means.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- OHIO REV. CODE § 1923.06: (C) The clerk of the court in which a complaint to evict is filed shall mail any summons by ordinary mail, along with a copy of the complaint, document, or other process to be served, to the defendant at the address set forth in the caption of the summons and to any address set forth in any written instructions furnished to the clerk. The mailing shall be evidenced by a certificate of mailing which the clerk shall complete and file.In addition to this ordinary mail service, the clerk also shall cause service of that process to be completed under either of the following:(1) Division (D) or (E) of this section or both, depending upon which of those two methods of service is requested by the plaintiff upon filing the complaint to evict;(2) Division (F) of this section if the action relates to a deceased manufactured home park resident.(D)(1) If requested, the clerk shall deliver sufficient copies of the summons, complaint, document, or other process to be served to, and service shall be made by, one of the following persons:(a) The sheriff of the county in which the premises are located when the process issues from a court of common pleas or county court;(b) The bailiff of the court for service when process issues from a municipal court;(c) Any person who is eighteen years of age or older, who is not a party, and who has been designated by order of the court to make service of process when process issues from any of the courts referred to in divisions (D)(1)(a) and (b) of this s

## ERROR — question 5883

- Jurisdiction: Tennessee
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is posting and mail a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: TENN. CODE § 29-18-115(A)(2)
- Retrieved citations: TN Code § 29-18-115 (2021), TN Code § 67-5-2415 (2021), TN Code § 13-30-117 (2021), TN Code § 29-30-106 (2021), TN Code § 48-15-105 (2021), TN Code § 20-2-215 (2021), TN Code § 61-3-121 (2021), TN Code § 61-2-106 (2021), TN Code § 48-208-105 (2021), TN Code § 20-2-205 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under TN Code § 29-18-115, if personal service is dispensed with, the plaintiff may serve process by posting a notice on the premises and sending a certified copy by mail.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- TENN. CODE § 29-18-115(A)(2): (2) In those cases specified in subdivision (a)(1), where personal service of process on the defendant is dispensed with, the proceeding shall be governed by §§ 21-1-203 — 21-1-205, and in addition thereto, the plaintiff shall post or cause to be posted on the front door or other front portion of the premises a copy of the publication notice at least fifteen (15) days prior to the date specified therein for the defendant to appear and make a defense.

## ERROR — question 6483

- Jurisdiction: Washington
- Question: Is it required that the evictions summons served to tenants describe list the reason for eviction?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: WASH. REV. CODE § 59.12.080, WASH. REV. CODE § 59.18.365
- Retrieved citations: WA Rev Code § 59.18.660 (2021), WA Rev Code § 59.20.080 (2021), WA Rev Code § 59.18.410 (2021), WA Rev Code § 59.18.365 (2021), WA Rev Code § 59.18.650 (2021), WA Rev Code § 59.18.057 (2021), WA Rev Code § 59.18.250 (2021), WA Rev Code § 59.18.352 (2021), WA Rev Code § 59.18.115 (2021), WA Rev Code § 59.18.625 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under RCW 59.18.365(1), the summons for an unlawful detainer action must contain the nature of the action in concise terms.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- WASH. REV. CODE § 59.12.080: The summons must state the names of the parties to the proceeding, the court in which the same is brought, the nature of the action, in concise terms, and the relief sought, and also the return day; and must notify the defendant to appear and answer within the time designated or that the relief sought will be taken against him or her. The summons must be directed to the defendant, and in case of summons by publication, be served at least five days before the return day designated therein. The summons must be served and returned in the same manner as summons in other actions is served and returned.
- WASH. REV. CODE § 59.18.365: (1) The summons must contain the names of the parties to the proceeding, the attorney or attorneys if any, the court in which the same is brought, the nature of the action, in concise terms, and the relief sought, and also the return day; and must notify the defendant to appear and answer within the time designated or that the relief sought will be taken against him or her. The summons must contain a street address for service of the notice of appearance or answer and, if available, a facsimile number for the plaintiff or the plaintiff's attorney, if represented. The summons must be served and returned in the same manner as a summons in other actions is served and returned.
(2) A defendant may serve a copy of an answer or notice of appearance by any of the following methods:
(a) By delivering a copy of the answer or notice of appearance to the person who signed the summons at the street address listed on the summons;
(b) By mailing a copy of the answer or notice of appearance addressed to the person who signed the summons to the street address listed on the summons;
(c) By facsimile to the facsimile number listed on the summons. Service by facsimile is complete upon successful transmission to the facsimile number listed upon the summons;
(d) As otherwise authorized by the superior court civil rules.
(3) The summons for unlawful detainer actions for tenancies covered by this chapter shall be substantially in the following form:
    IN THE SUPERIOR COURT OF THE
    STATE OF WAS

## ERROR — question 6581

- Jurisdiction: West Virginia
- Question: Must a landlord halt the eviction process after filing but prior to the judgment if the tenant is unable to pay rent due to military service?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: W. VA. CODE § 37-6-23
- Retrieved citations: WV Code § 55-3B-4 (2021), WV Code § 4-1-17 (2021), WV Code § 15-1F-11 (2021), WV Code § 55-17-2 (2021), WV Code § 48-24-101 (2021), WV Code § 50-4-5 (2021), WV Code § 29A-1-2 (2021), WV Code § 37-15-6a (2021), WV Code § 55-3A-1 (2021), WV Code § 37-6-19 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under WV Code § 15-1F-11, a member of the West Virginia National Guard on state active duty for 30 days or more is entitled to the same protections afforded by the federal Servicemembers Civil Relief Act.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- W. VA. CODE § 37-6-23: If any party having a right or claim to such lands shall, at any time before the trial in such action of ejectment or of unlawful detainer, pay or tender to the party entitled to such rent, or to his attorney in the cause, or pay into court, all the rents and arrears, with interest and costs, all further proceedings in the action shall cease. If the person claiming the land shall, upon bill filed as aforesaid, be relieved in equity, he shall hold the land as before the proceedings began, without a new lease or conveyance.

## ERROR — question 6603

- Jurisdiction: Alaska
- Question: In an eviction action, can a tenant raise "any legal defense" available to them? This is true when the relevant law refers broadly to all defenses that might be raised.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: ALASKA STAT. § 34.03.190(A), ALASKA STAT. § 34.03.210, ALASKA STAT. § 34.03.180, ALASKA STAT. § 34.03.240, ALASKA STAT. § 34.03.310(B)
- Retrieved citations: AK Stat § 09.45.090 (2021), AK Stat § 34.03.190 (2021), AK Stat § 25.30.360 (2021), AK Stat § 09.45.690 (2021), AK Stat § 09.45.105 (2021), AK Stat § 09.50.253 (2021), AK Stat § 44.62.200 (2021), AK Stat § 34.03.310 (2021), AK Stat § 12.47.100 (2021), AK Stat § 46.15.166 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under AK Stat § 34.03.190(a), a tenant in an action for possession based on nonpayment of rent may counterclaim for any amount recoverable under the rental agreement or the chapter.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- ALASKA STAT. § 34.03.190(A): (a) In an action for possession based upon nonpayment of the rent or in an action for rent when the tenant is in possession, the tenant may counterclaim for any amount recoverable under the rental agreement or this chapter. If a counterclaim is made, the court shall determine whether the defense is supported by the evidence and, if so, may order that
- ALASKA STAT. § 34.03.210: If the landlord unlawfully removes or excludes the tenant from the premises or wilfully diminishes services to the tenant by interrupting or causing the interruption of electric, gas, water, sanitary, or other essential service to the tenant, the tenant may recover possession or terminate the rental agreement and, in either case, recover an amount not to exceed one and one-half times the actual damages. If the rental agreement is terminated, the landlord shall return all prepaid rent and security deposits recoverable by the tenant under AS 34.03.070.
- ALASKA STAT. § 34.03.180: (a) If, contrary to the rental agreement or AS 34.03.100, the landlord deliberately or negligently fails to supply running water, hot water, heat, sanitary facilities, or other essential services, the tenant may give written notice to the landlord specifying the breach and may immediately
(1) procure reasonable amounts of hot water, running water, heat, sanitary facilities, and essential services during the period of the landlord's noncompliance and deduct their actual and reasonable cost from the rent;
(b) A tenant who proceeds under this section may not proceed under AS 34.03.160 as to that breach.
(c) Rights do not arise under this section until the tenant has given written notice to the landlord. Rights do not arise under this section if the condition was caused by the deliberate or negligent act or omission of the tenant, a member of the tenant's family, or other person on the premises with the tenant's consent.
- ALASKA STAT. § 34.03.240: Acceptance of rent with knowledge of a default by the tenant or acceptance of performance by the tenant that varies from the terms of the rental agreement or rules or regulations subsequently adopted by the landlord constitutes a waiver of the right of the landlord to terminate the rental agreement for that breach, unless otherwise agreed after the breach has occurred.
- ALASKA STAT. § 34.03.310(B): (b) If the landlord acts in violation of (a) of this section, the tenant is entitled to the remedies provided in AS 34.03.210 and has a defense in an action against the tenant for possession.

## ERROR — question 7075

- Jurisdiction: North Carolina
- Question: In an eviction action, can a tenant rebut/raise the defense that eviction is unlawful because it was motivated by a legally recognized form of discrimination?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.C. GEN. STAT. § 42-37.1(B), N.C. GEN. STAT. § 42-64(A)(1)-(2)
- Retrieved citations: NC Gen Stat § 41A-5 (2021), NC Gen Stat § 42-37.1 (2021), NC Gen Stat § 41A-4 (2021), NC Gen Stat § 160A-499.2 (2021), NC Gen Stat § 42A-23 (2021), NC Gen Stat § 42A-33 (2021), NC Gen Stat § 115D-77 (2021), NC Gen Stat § 18B-1215 (2021), NC Gen Stat § 42-26 (2021), NC Gen Stat § 7A-222 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: While the provided statutes do not explicitly list discrimination as a defense for summary ejectment, NC Gen Stat § 41A-4 defines discriminatory housing practices as unlawful, and § 7A-222 allows defendants to introduce evidence in small claim actions.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.C. GEN. STAT. § 42-37.1(B): (b) In an action for summary ejectment pursuant to G.S. 42-26, a tenant may raise the affirmative defense of retaliatory eviction and may present evidence that the landlord's action is substantially in response to the occurrence within 12 months of the filing of such action of one or more of the protected acts described in subsection (a) of this section.
- N.C. GEN. STAT. § 42-64(A)(1)-(2): (a) Affirmative Defense. – The court shall refrain from ordering the complete eviction of a tenant pursuant to G.S. 42-63(a) where the tenant has established that the tenant was not involved in the criminal activity and that:(1) The tenant did not know or have reason to know that criminal activity was occurring or would likely occur on or within the individual rental unit, that the individual rental unit was used in any way in furtherance of or to promote criminal activity, or that any member of the tenant's household or any guest has engaged in criminal activity on or in the immediate vicinity of any portion of the entire premises; or(2) The tenant had done everything that could reasonably be expected under the circumstances to prevent the commission of the criminal activity, such as requesting the landlord to remove the offending household member's name from the lease, reporting prior criminal activity to appropriate law enforcement authorities, seeking assistance from social service or counseling agencies, denying permission, if feasible, for the offending household member to reside in the unit, or seeking assistance from church or religious organizations. Notwithstanding the court's denial of eviction of the tenant, if the plaintiff has proven that an evictable offense under G.S. 42-63 was committed by someone other than the tenant, the court shall order such other relief as the court deems appropriate to protect the interests of the landlord and neighbors of the tenant,

## ERROR — question 8121

- Jurisdiction: Nevada
- Question: Is the term 'Restitution of premises' used to refer to the order from the court to the authorities to remove a tenant?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: NEV. REV. STAT. § 40.280, NEV. REV. STAT. § 40.253
- Retrieved citations: NV Rev Stat § 118C.210 (2021), NV Rev Stat § 40.420 (2021), NV Rev Stat § 40.2542 (2021), NV Rev Stat § 40.253 (2021), NV Rev Stat § 40.416 (2021), NV Rev Stat § 40.254 (2021), NV Rev Stat § 40.2545 (2021), NV Rev Stat § 118A.390 (2021), NV Rev Stat § 40.414 (2021), NV Rev Stat § 315.041 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under NRS 40.420, a writ of restitution is an order commanding a sheriff or constable to remove a person from the premises and restore peaceable possession to the plaintiff.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- NEV. REV. STAT. § 40.280: (c) A writ of restitution is issued pursuant to NRS 40.290 to 40.420, inclusive; or
- NEV. REV. STAT. § 40.253: 3. A notice served pursuant to subsection 1 or 2 must:(a) Identify the court that has jurisdiction over the matter; and(b) Advise the tenant:(1) Of the tenant's right to contest the matter by filing, within the time specified in subsection 1 for the payment of the rent or surrender of the premises, an affidavit with the court that has jurisdiction over the matter stating that the tenant has tendered payment or is not in default in the payment of the rent;(2) That if the court determines that the tenant is guilty of an unlawful detainer, the court may issue a summary order for removal of the tenant or an order providing for the nonadmittance of the tenant, directing the sheriff or constable of the county to post the order in a conspicuous place on the premises not later than 24 hours after the order is received by the sheriff or constable. The sheriff or constable shall remove the tenant not earlier than 24 hours but not later than 36 hours after the posting of the order; and(3) That, pursuant to NRS 118A.390, a tenant may seek relief if a landlord unlawfully removes the tenant from the premises or excludes the tenant by blocking or attempting to block the tenant's entry upon the premises or willfully interrupts or causes or permits the interruption of an essential service required by the rental agreement or chapter 118A of NRS.

## ERROR — question 8171

- Jurisdiction: New Mexico
- Question: Is the term 'Order of possession' used to refer to the order from the court to the authorities to remove a tenant?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.M. STAT. § 47-8-46
- Retrieved citations: NM Stat § 35-10-4 (2021), NM Stat § 47-8-35 (2021), NM Stat § 47-8-8 (2021), NM Stat § 35-10-1 (2021), NM Stat § 47-8-36 (2021), NM Stat § 47-8-46 (2021), NM Stat § 35-10-6 (2021), NM Stat § 47-8-49 (2021), NM Stat § 47-10-9 (2021), NM Stat § 4-41-14 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: NM Stat § 47-10-9(B) uses the term "order of court" to refer to the order under which the sheriff will superintend the removal of a mobile home.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.M. STAT. § 47-8-46: A. Upon petition for restitution filed by the owner if judgment is rendered against the defendant for restitution of the premises, the court shall declare the forfeiture of the rental agreement and shall, at the request of the plaintiff or his attorney, issue a writ of restitution directing the sheriff to restore possession of the premises to the plaintiff on a specified date not less than three nor more than seven days after entry of judgment.

## ERROR — question 8215

- Jurisdiction: North Carolina
- Question: Is the term 'Order of possession' used to refer to the order from the court to the authorities to remove a tenant?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.C. GEN. STAT. § 42-36.2(A)
- Retrieved citations: NC Gen Stat § 42-36.2 (2021), NC Gen Stat § 1-339.29 (2021), NC Gen Stat § 46A-59 (2021), NC Gen Stat § 1-339.68 (2021), NC Gen Stat § 42-35 (2021), NC Gen Stat § 45-21.29 (2021), NC Gen Stat § 42-36.1A (2021), NC Gen Stat § 42-34.1 (2021), NC Gen Stat § 42-36.3 (2021), NC Gen Stat § 160D-1129 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under NC Gen Stat § 1-339.29(d), an order for possession is directed to the sheriff and authorizes him to remove the party in possession from the premises.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.C. GEN. STAT. § 42-36.2(A): (a) When Sheriff May Remove Property. – Before removing a tenant's personal property from demised premises pursuant to a writ for possession of real property or an order, the sheriff shall give the tenant notice of the approximate time the writ will be executed. The time within which the sheriff shall have to execute the writ shall be no more than five days from the sheriff's receipt thereof. The sheriff shall remove the tenant's property, as provided in the writ, no earlier than the time specified in the notice, unless:

## ERROR — question 8699

- Jurisdiction: Maryland
- Question: Does the law require that writs of execution not be executed on weekends?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: MD. CODE, REAL PROPERTY § 8-401, MD. CODE, REAL PROPERTY § 8-401
- Retrieved citations: MD. Tax - Property Code Ann. §  1-303 (2021), MD. Courts and Judicial Proceedings Code Ann. §  6-302 (2021), MD. Local Government Code Ann. §  20-103 (2021), MD. Real Property Code Ann. §  7-105.11 (2021), MD. Tax - General Code Ann. §  1-201 (2021), MD. Real Property Code Ann. §  8-401 (2021), MD. Real Property Code Ann. §  14-120 (2021), MD. Courts and Judicial Proceedings Code Ann. §  2-327 (2021), MD. Real Property Code Ann. §  8-402.1 (2021), MD. Environment Code Ann. §  7-256.1 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under MD. Courts and Judicial Proceedings Code Ann. § 6-302(b), a writ of distraint, or for eviction or possession, may not be served on Sunday.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- MD. CODE, REAL PROPERTY § 8-401: (2) (i) The administrative judge of any district may stay the execution of a warrant of restitution of a residential property, from day to day, in the event of extreme weather conditions.
- MD. CODE, REAL PROPERTY § 8-401: (4) The court may, upon presentation of a certificate signed by a physician certifying that surrender of the premises within this 4–day period would endanger the health or life of the tenant or any other occupant of the premises, extend the time for surrender of the premises as justice may require but not more than 15 days after the trial.

## ERROR — question 8736

- Jurisdiction: New York
- Question: Does a tenant's ongoing military service require the postponement of the execution of a writ of eviction?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: N.Y. REAL PROP. ACTS. LAW § 749(2)(A), N.Y. REAL PROP. ACTS. LAW § 749(3), N.Y. REAL PROP. ACTS. LAW § 753(1)
- Retrieved citations: NY Mil L § 302 (2021), NY Mil L § 309 (2021), NY Mil L § 306 (2021), NY Mil L § 307 (2021), NY Mil L § 304 (2021), NY Real Prop Actions L § 755 (2021), NY Mil L § 313 (2021), NY Real Prop Actions L § 751 (2021), NY Real Prop Actions L § 753 (2021), NY Mil L § 313-A (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under NY Mil L § 309, no eviction may be made during the period of military service for premises occupied for dwelling purposes by a person in military service or their dependents, except upon leave of court.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- N.Y. REAL PROP. ACTS. LAW § 749(2)(A): 2. (a) The officer to whom the warrant is directed and delivered shall give at least fourteen days' notice, in writing and in the manner prescribed in this article for the service of a notice of petition, to the person or persons to be evicted or dispossessed and shall execute the warrant on a business day between the hours of sunrise and sunset.
- N.Y. REAL PROP. ACTS. LAW § 749(3): 3. Nothing contained herein shall deprive the court of the power to stay or vacate such warrant for good cause shown prior to the execution thereof, or to restore the tenant to possession subsequent to execution of the warrant.
- N.Y. REAL PROP. ACTS. LAW § 753(1): 1. In a proceeding to recover the possession of premises occupied for dwelling purposes, other than a room or rooms in an hotel, lodging house, or rooming house, the court, on application of the occupant, may stay the issuance of a warrant and also stay any execution to collect the costs of the proceeding for a period of not more than one year, if it appears that the premises are used for dwelling purposes; that the application is made in good faith; that the applicant cannot within the neighborhood secure suitable premises similar to those occupied by the applicant and that the applicant made due and reasonable efforts to secure such other premises, or that by reason of other facts it would occasion extreme hardship to the applicant or the applicant's family if the stay were not granted. In determining whether refusal to grant a stay would occasion extreme hardship, the court shall consider serious ill health, significant exacerbation of an ongoing condition, a child's enrollment in a local school, and any other extenuating life circumstances affecting the ability of the applicant or the applicant's family to relocate and maintain quality of life. The court shall consider any substantial hardship the stay may impose on the landlord in determining whether to grant the stay or in setting the length or other terms of the stay. In an application brought outside a city of one million or more, the term "neighborhood" shall be construed to mean (i) the same town, village or city wh

## ERROR — question 8758

- Jurisdiction: Oregon
- Question: Does the law require that writs of execution be postponed for good cause? This includes when the law states that the court shall specify the time when the tenant must vacate the property, taking into consideration the possibility of harm to the parties and other material facts; or when the court can postpone execution if it deemed additional time was appropriate.
- Gold answer: No
- Predicted answer: Yes
- Gold citations: OR. REV. STAT. § 105.159
- Retrieved citations: OR Rev Stat § 18.932 (2021), OR Rev Stat § 105.161 (2021), OR Rev Stat § 105.159 (2021), OR Rev Stat § 133.060 (2021), OR Rev Stat § 105.148 (2021), OR Rev Stat § 105.156 (2021), OR Rev Stat § 18.830 (2021), OR Rev Stat § 30.990 (2021), OR Rev Stat § 18.862 (2021), OR Rev Stat § 18.887 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under ORS 105.161(3), the court may extend the operation of a writ of execution that has not been enforced within 30 days based on a showing of good cause by the sheriff.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- OR. REV. STAT. § 105.159: (1)Notwithstanding ORCP 10, the four-day period specified in ORS 105.151 (Enforcement of judgment of restitution) (2) shall:(a)Commence at 12:01 a.m. on the day after mailing and service of the notice of restitution pursuant to ORS 105.158 (Service of notice of restitution), including a Saturday or a Sunday or other legal holiday; and(b)End at 11:59 p.m. on the fourth calendar day after the mailing and service except that if the fourth day is a Saturday or a Sunday or other legal holiday, the period shall end at 11:59 p.m. on the day preceding the next judicial day.(2)Except as provided in subsection (3) of this section, at any time after the expiration of the period provided in the notice of restitution, the plaintiff may request that the clerk of the court issue a writ of execution of judgment of restitution directing the sheriff to enforce the judgment of restitution by returning possession of the premises to the plaintiff. After payment of any required fees, the clerk shall issue the writ in substantially the form provided by ORS 105.156 (Form of writ of execution for judgment of restitution).(3)Unless the judgment otherwise provides, the clerk may not issue a notice of restitution or a writ of execution of judgment of restitution more than 60 days after the judgment is entered or after any date for possession as specified in the judgment, whichever is later.

## ERROR — question 9021

- Jurisdiction: Missouri
- Question: Is the municipal police department an entity empowered by law to execute a writ of eviction?
- Gold answer: No
- Predicted answer: Yes
- Gold citations: MO. REV. STAT. § 534.355
- Retrieved citations: MO Rev Stat § 441.060 (2021), MO Rev Stat § 441.770 (2021), MO Rev Stat § 535.040 (2021), MO Rev Stat § 524.260 (2021), MO Rev Stat § 513.315 (2021), MO Rev Stat § 521.260 (2021), MO Rev Stat § 525.010 (2021), MO Rev Stat § 511.290 (2021), MO Rev Stat § 47.330 (2021), MO Rev Stat § 429.340 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under MO Rev Stat § 441.060(5), a landlord may break and remove locks to take possession in the presence of a municipal law enforcement officer if a service officer fails to deliver possession within seven days of the writ.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- MO. REV. STAT. § 534.355: In an action pursuant to chapter 441, chapter 524, chapter 535, or this chapter, the court in entering a judgment for possession of the premises, at the request of the prevailing party, may order the sheriff or appropriate officer to deliver possession of the premises to the prevailing party within fifteen days of the date the judgment becomes final. Said order may be withdrawn at the request of the prevailing party.

## CORRECT — question 470

- Jurisdiction: Virginia
- Question: Does the law allow a landlord to include a lease provision whereby a tenant waives their right to notice?
- Gold answer: No
- Predicted answer: No
- Gold citations: VA. CODE § 55.1-1208, VA. CODE § 55.1-1245
- Retrieved citations: VA Code § 55.1-1208 (2021), VA Code § 55.1-1410 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1204 (2021), WV Code § 37-15-4 (2021), WV Code § 37-6A-2 (2021), VA Code § 55.1-1309 (2021), WV Code § 37-6-11 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under VA Code § 55.1-1208, a rental agreement cannot contain provisions where a tenant agrees to waive or forgo rights or remedies under the chapter.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VA. CODE § 55.1-1208: A. A rental agreement shall not contain provisions that the tenant:
1. Agrees to waive or forgo rights or remedies under this chapter;
2. Agrees to waive or forgo rights or remedies pertaining to the 120-day conversion or rehabilitation notice required in the Virginia Condominium Act (§ 55.1-1900 et seq.) or the Virginia Real Estate Cooperative Act (§ 55.1-2100 et seq.) or under § 55.1-1410;
3. Authorizes any person to confess judgment on a claim arising out of the rental agreement;
4. Agrees to pay the landlord's attorney fees except as provided in this chapter;
5. Agrees to the exculpation or limitation of any liability of the landlord to the tenant arising under law or to indemnify the landlord for that liability or any associated costs;
6. Agrees as a condition of tenancy in public housing to a prohibition or restriction of any lawful possession of a firearm within individual dwelling units unless required by federal law or regulation; or
7. Agrees to both the payment of a security deposit and the provision of a bond or commercial insurance policy purchased by the tenant to secure the performance of the terms and conditions of a rental agreement, if the total of the security deposit and the bond or insurance coverage exceeds the amount of two months' periodic rent.
B. Any provision prohibited by subsection A that is included in a rental agreement is unenforceable. If a landlord brings an action to enforce any such provision, the tenant may recover actual damages sustained
- VA. CODE § 55.1-1245: A. Except as otherwise provided in this chapter, if there is a material noncompliance by the tenant with the rental agreement or a violation of § 55.1-1227 materially affecting health and safety, the landlord may serve a written notice on the tenant specifying the acts and omissions constituting the breach and stating that the rental agreement will terminate upon a date not less than 30 days after receipt of the notice if the breach is not remedied in 21 days and that the rental agreement shall terminate as provided in the notice.

## CORRECT — question 930

- Jurisdiction: Colorado
- Question: Can a landlord evict a tenant if the property is made uninhabitable?
- Gold answer: No
- Predicted answer: No
- Gold citations: COLO. REV. STAT. § 13-40-104(1)(C), COLO. REV. STAT. § 13-40-104(1)(D), COLO. REV. STAT. § 13-40-107.5(3), COLO. REV. STAT. § 13-40-104(1)(D.5), COLO. REV. STAT. § 13-40-104(1)(E)
- Retrieved citations: CO Code § 38-12-507 (2021), CO Code § 38-12-503 (2021), CO Code § 38-12-508 (2021), CO Code § 38-12-504 (2021), CO Code § 38-12-204.3 (2021), CO Code § 13-40-104 (2021), CO Code § 38-12-104 (2021), CO Code § 13-40-101 (2021), CO Code § 13-40-107.5 (2021), CO Code § 13-40-105 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under CO Code § 38-12-508, a tenant may assert an alleged breach of the warranty of habitability as an affirmative defense in an action for possession based on nonpayment of rent.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- COLO. REV. STAT. § 13-40-104(1)(C): (c) When any lessee or tenant at will, or by sufferance, or for any part of a year, or for one or more years, of any real property, including a specific or undivided portion of a building or dwelling, holds over and continues in possession of the demised premises, or any portion thereof, after the expiration of the term for which the same were leased, or after such tenancy, at will or sufferance, has been terminated by either party;
- COLO. REV. STAT. § 13-40-104(1)(D): (d) When such tenant or lessee holds over without permission of the tenant's or lessee's landlord after any default in the payment of rent pursuant to the agreement under which the tenant or lessee holds, and, ten days' notice in writing has been duly served upon the tenant or lessee holding over, requiring in the alternative the payment of the rent or the possession of the premises; except that, for a nonresidential agreement or an employer-provided housing agreement, three days' notice is required pursuant to this section, and for an exempt residential agreement, five days' notice is required pursuant to this section. No such agreement shall contain a waiver by the tenant of the notice requirement of this subsection (1)(d). It is not necessary, in order to work a forfeiture of such agreement for nonpayment of rent, to make a demand for such rent on the day on which the same becomes due; but a failure to pay such rent upon demand, when made, works a forfeiture.
- COLO. REV. STAT. § 13-40-107.5(3): (3) As used in this section, "substantial violation" means any act or series of acts by the tenant or any guest or invitee of the tenant that, when considered together:(a) Occurs on or near the premises and endangers the person or willfully and substantially endangers the property of the landlord, any co-tenant, or any person living on or near the premises; or(b) Occurs on or near the premises and constitutes a violent or drug-related felony prohibited under article 3, 4, 6, 7, 9, 10, 12, or 18 of title 18, C.R.S.; or(c) Occurs on the tenant's leased premises or the common areas, hallway, grounds, parking lot, or other area located in the same building or complex in which the tenant's leased premises are located and constitutes a criminal act in violation of federal or state law or local ordinance that:(I) Carries a potential sentence of incarceration of one hundred eighty days or more; and(II) Has been declared to be a public nuisance under state law or local ordinance based on a state statute.
- COLO. REV. STAT. § 13-40-104(1)(D.5): (d.5) When such tenant or lessee holds over, without the permission of the landlord, contrary to any condition or covenant the violation of which is defined as a substantial violation in section 13-40-107.5, and notice in writing has been duly served upon such tenant or lessee in accordance with section 13-40-107.5;
- COLO. REV. STAT. § 13-40-104(1)(E): (e) When such tenant or lessee holds over, without such permission, contrary to any other condition or covenant of the agreement under which such tenant or lessee holds, and ten days' notice in writing has been duly served upon such tenant or lessee requiring in the alternative the compliance with such condition or covenant or the delivery of the possession of the premises so held; except that, for a nonresidential agreement or an employer-provided housing agreement, three days' notice is required pursuant to this section, and for an exempt residential agreement, five days' notice is required pursuant to this section.

## CORRECT — question 2318

- Jurisdiction: District of Columbia
- Question: Are damages available to a tenant who is unlawfully evicted?
- Gold answer: Yes
- Predicted answer: Yes
- Gold citations: D.C. CODE § 42-3402.10(E), D.C. CODE § 42-3405.10, D.C. CODE § 42-3505.51(B)(2), D.C. CODE § 42-3509.01(A-1), D.C. CODE § 42-3509.01(B), D.C. CODE § 42-3405.03
- Retrieved citations: DC Code § 42-3505.01a (2021), DC Code § 42-3505.01a (2021), DC Code § 42-3602 (2021), DC Code § 42-3505.01 (2021), DC Code § 42-3505.09 (2021), DC Code § 42-3505.02 (2021), DC Code § 42-3507.01 (2021), DC Code § 42-3509.02 (2021), DC Code § 42-3601 (2021), DC Code § 42-3507.05 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: Yes
Reason: Under DC Code § 42-3505.01a(d)(4)(C), a tenant has a right to injunctive relief if a housing provider fails to grant access to retrieve personal property following an eviction.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- D.C. CODE § 42-3402.10(E): (e) The Mayor may impose civil fines, penalties, and fees for any infraction of the provisions of this section, or any rules issued under the authority of this section pursuant to Chapter 18 of Title 2 [§ 2-1801 et seq.]. Adjudication of any infraction of this chapter shall be pursuant to Chapter 18 of Title 2 [§ 2-1801 et seq.].
- D.C. CODE § 42-3405.10: Any person who wilfully violates any provision of this chapter or any rule adopted under or order issued pursuant to this chapter or any person who wilfully in an application makes any false statement of a material fact or omits to state a material fact shall be fined not less than $1,000 or double the amount of gain from the transaction, whichever is larger, but not more than $50,000; or such person may be imprisoned for no more than 6 months; or both, for each offense. Prosecution for violations of this chapter shall be brought in the name of the District of Columbia by the Office of the Corporation Counsel.
- D.C. CODE § 42-3505.51(B)(2): (2) Upon a showing by the tenant that the housing provider has entered a unit in violation of this section, or has repeatedly made unreasonable demands for entry, any court of competent jurisdiction may enjoin the housing provider from that behavior and may assess appropriate damages against the housing provider for breach of the tenant's right to quiet enjoyment of the premises.
- D.C. CODE § 42-3509.01(A-1): (a-1) Any housing provider who knowingly or willfully violates § 42-3505.31, or § 42-3505.01(a), regarding a prohibited eviction for the nonpayment of a late fee, shall be liable to the tenant for the amount by which the late fee exceeds the allowable late fee, or for treble that amount in the event of bad faith, and shall be subject to a civil fine of at least $100 and not more than $ 5,000 for each violation.
- D.C. CODE § 42-3509.01(B): (b) Any person who wilfully (1) collects a rent increase after it has been disapproved under this chapter, until and unless the disapproval has been reversed by a court of competent jurisdiction, (2) makes a false statement in any document filed under this chapter, (3) commits any other act in violation of any provision of this chapter or of any final administrative order issued under this chapter, or (4) fails to meet obligations required under this chapter shall be subject to a civil fine of not more than $5,000 for each violation.
- D.C. CODE § 42-3405.03: An aggrieved owner, tenant, or tenant organization may seek enforcement of any right or provision under this chapter through a civil action in law or equity, and, upon prevailing, may seek an award of costs and reasonable attorney fees. In an equitable action, the public policy of this chapter favors the waiver of bond requirements to the extent permissible under law or court rule.

## CORRECT — question 3836

- Jurisdiction: Virginia
- Question: Does the law require landlords to provide information on how to cure when giving tenants notice to vacate the property?
- Gold answer: Yes
- Predicted answer: Yes
- Gold citations: VA. CODE § 55.1-1245, VA. CODE § 55.1-1245
- Retrieved citations: VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1245 (2021), VA Code § 55.1-1262 (2021), VA Code § 55.1-1250 (2021), VA Code § 55.1-1251 (2021), VA Code § 55.1-1234 (2021), VA Code § 55.1-1229 (2021), VA Code § 55.1-1230 (2021), VA Code § 55.1-1244 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under VA Code § 55.1-1245(A), a landlord must serve a written notice specifying the acts and omissions constituting the breach and stating that the agreement will terminate if the breach is not remedied within 21 days.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- VA. CODE § 55.1-1245: A. Except as otherwise provided in this chapter, if there is a material noncompliance by the tenant with the rental agreement or a violation of § 55.1-1227 materially affecting health and safety, the landlord may serve a written notice on the tenant specifying the acts and omissions constituting the breach and stating that the rental agreement will terminate upon a date not less than 30 days after receipt of the notice if the breach is not remedied in 21 days and that the rental agreement shall terminate as provided in the notice.
- VA. CODE § 55.1-1245: For a landlord who owns more than four rental dwelling units or more than a 10 percent interest in more than four rental dwelling units, whether individually or through a business entity, in the Commonwealth, if rent is unpaid when due, the landlord shall serve upon the tenant a written notice informing the tenant of the total amount due and owed. The written notice shall also offer the tenant a payment plan under which the tenant shall be required to pay the total amount due and owed in equal monthly installments over a period of the lesser of six months or the time remaining under the rental agreement. The total amount due and owed under a payment plan shall not include any late fees, and no late fees shall be assessed during any time period in which a tenant is making timely payments under a payment plan. This notice shall also inform the tenant that if the tenant fails to either pay the total amount due and owed or enter into the payment plan offered, or an alternative payment arrangement acceptable to the landlord, within 14 days of receiving the written notice from the landlord, the landlord may terminate the rental agreement and proceed to obtain possession of the premises as provided in § 55.1-1251. If the tenant fails to pay in full or enter into a payment plan with the landlord within 14 days of when the notice is served on him, the landlord may terminate the rental agreement and proceed to obtain possession of the premises as provided in § 55.1-1251. If the tenant

## CORRECT — question 5363

- Jurisdiction: Colorado
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is personal service to a suitable person other than defendant and mail a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: No
- Gold citations: COLO. REV. STAT. § 13-40-112(2)
- Retrieved citations: CO Code § 13-40-101 (2021), CO Code § 13-40-112 (2021), CO Code § 19-2.5-501 (2021), CO Code § 19-3-503 (2021), CO Code § 13-40-104 (2021), CO Code § 1-45-111.7 (2021), CO Code § 19-4-109 (2021), CO Code § 13-40-119 (2021), CO Code § 13-40-113 (2021), CO Code § 14-10-107 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under CO Code § 13-40-112, if personal service cannot be had, the permitted secondary methods are posting a copy of the summons and complaint on the premises and mailing a copy to the defendant via first-class mail.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- COLO. REV. STAT. § 13-40-112(2): (2) If personal service cannot be had upon the defendant by a person qualified under the Colorado rules of civil procedure to serve process, after having made diligent effort to make such personal service, such person may make service by posting a copy of the summons and the complaint in some conspicuous place upon the premises. In addition thereto, the plaintiff shall mail, no later than the next business day following the day on which he or she files the complaint, a copy of the summons, or, in the event that an alias summons is issued, a copy of the alias summons, and a copy of the complaint to the defendant at the premises by postage prepaid, first-class mail.

## CORRECT — question 5686

- Jurisdiction: Nevada
- Question: Secondary methods of service are defined as those methods that may be used if the primary method is unsuccessful. Is certified mail a permitted secondary method of service for an eviction action?
- Gold answer: No
- Predicted answer: No
- Gold citations: NEV. REV. STAT. § 40.280
- Retrieved citations: NV Rev Stat § 107.087 (2021), NV Rev Stat § 315.051 (2021), NV Rev Stat § 21.130 (2021), NV Rev Stat § 14.030 (2021), NV Rev Stat § 680A.260 (2021), NV Rev Stat § 40.2545 (2021), NV Rev Stat § 40.2542 (2021), NV Rev Stat § 14.080 (2021), NV Rev Stat § 40.253 (2021), NV Rev Stat § 143.190 (2021)
- Any annotated statute retrieved: False
- Model response: Final answer: No
Reason: Under NRS 40.253 and NRS 40.2542, if personal service is not delivered, the secondary method for serving a notice to surrender is posting a copy on the premises and mailing it by overnight mail, not certified mail.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- NEV. REV. STAT. § 40.280: 1. Except as otherwise provided in NRS 40.253 and 40.2542, the notices required by NRS 40.251 to 40.260, inclusive, must be served by the sheriff, a constable, a person who is licensed as a process server pursuant to chapter 648 of NRS or the agent of an attorney licensed to practice in this State:(a) By delivering a copy to the tenant personally.(b) If the tenant is absent from the tenant's place of residence or from the tenant's usual place of business, by leaving a copy with a person of suitable age and discretion at either place and mailing a copy to the tenant at the tenant's place of residence or place of business.(c) If the place of residence or business cannot be ascertained, or a person of suitable age or discretion cannot be found there, by posting a copy in a conspicuous place on the leased property, delivering a copy to a person there residing, if the person can be found, and mailing a copy to the tenant at the place where the leased property is situated.

## CORRECT — question 6511

- Jurisdiction: Wyoming
- Question: Is it required that the evictions summons served to tenants mention the tenant's right to a jury trial?
- Gold answer: No
- Predicted answer: No
- Gold citations: WYO. STAT. § 1-21-1004
- Retrieved citations: WY Stat § 1-21-1303 (2021), WY Stat § 30-5-111 (2021), WY Stat § 2-6-302 (2021), WY Stat § 1-21-1004 (2021), WY Stat § 1-6-301 (2021), WY Stat § 1-21-1008 (2021), WY Stat § 1-21-1211 (2021), WY Stat § 1-21-1003 (2021), WY Stat § 7-8-103 (2021), WY Stat § 39-11-102 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: WY Stat § 1-21-1004 only requires that the summons state the cause of the complaint and the time and place of trial.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- WYO. STAT. § 1-21-1004: The summons shall state the cause of the complaint against the defendant, the time and place of trial and shall be served and returned as in other cases. Such service shall be not less than three (3) nor more than twelve (12) days before the day of trial set by the judge. The defendant shall not be required to file a written answer to the complaint as a condition of being allowed to participate fully in the trial.

## CORRECT — question 7317

- Jurisdiction: Wisconsin
- Question: In an eviction action, can a tenant rebut/raise the defense that unpaid rent was lawfully withheld? This includes where the law allows a tenant to procure reasonable alternative housing due to lack of repairs or services, and was excused from paying rent, or where the law allows a tenant to abate rent either in part or in full due to lack of repairs.
- Gold answer: Yes
- Predicted answer: Yes
- Gold citations: WIS. STAT. § 106.50(5M)(DM), WIS. STAT. § 704.07(4), WIS. STAT. § 704.14, WIS. STAT. § 704.45(1)
- Retrieved citations: WI Stat § 704.07 (2021), WI Stat § 704.28 (2021), WI Stat § 704.44 (2021), WI Stat § 704.17 (2021), WI Stat § 704.29 (2021), WI Stat § 704.03 (2021), WI Stat § 799.40 (2021), WI Stat § 704.14 (2021), WI Stat § 704.27 (2021), WI Stat § 704.31 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: Yes
Reason: Under WI Stat § 704.07(4), if the premises become untenantable due to a health hazard or substantial violation, rent abates to the extent the tenant is deprived of full normal use, providing a legal basis for withholding or abatement.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- WIS. STAT. § 106.50(5M)(DM): (dm) It is not discrimination based on status as a victim of domestic abuse, sexual assault, or stalking for a landlord to bring an action for eviction of a tenant based on a violation of the rental agreement or of a statute that entitles the landlord to possession of the premises, unless subd. 1. or 2. applies. A tenant has a defense to an action for eviction brought by a landlord if the tenant proves by a preponderance of the evidence that the landlord knew or should have known any of the following:1. That the tenant is a victim of domestic abuse, sexual assault, or stalking and that the basis for the action for eviction is conduct that related to the commission of domestic abuse, sexual assault, or stalking by a person who was not the invited guest of the tenant.2. That the tenant is a victim of domestic abuse, sexual assault, or stalking, that the basis for the action for eviction is conduct that related to the commission of domestic abuse, sexual assault, or stalking by a person who was the invited guest of the tenant, and that the tenant has done one of the following:a. Sought an injunction under s. 813.12, 813.122, 813.123, or 813.125 enjoining the person from appearing on the premises.b. Upon receiving notice under s. 704.17, provided a written statement to the landlord indicating that the person will no longer be an invited guest of the tenant and has not subsequently invited the person to be a guest of the tenant.
- WIS. STAT. § 704.07(4): (4)  Untenantability. If the premises become untenantable because of damage by fire, water, or other casualty or because of any condition hazardous to health, or if there is a substantial violation of sub. (2) materially affecting the health or safety of the tenant, the tenant may remove from the premises unless the landlord proceeds promptly to repair or rebuild or eliminate the health hazard or the substantial violation of sub. (2) materially affecting the health or safety of the tenant; or the tenant may remove if the inconvenience to the tenant by reason of the nature and period of repair, rebuilding, or elimination would impose undue hardship on the tenant. If the tenant remains in possession and the condition materially affects the health or safety of the tenant or substantially affects the use and occupancy of the premises, rent abates to the extent the tenant is deprived of the full normal use of the premises. This section does not authorize rent to be withheld in full, if the tenant remains in possession. If the tenant justifiably moves out under this subsection, the tenant is not liable for rent after the premises become untenantable and the landlord must repay any rent paid in advance apportioned to the period after the premises become untenantable. This subsection is inapplicable if the damage or condition is caused by negligence or improper use by the tenant.
- WIS. STAT. § 704.14: A residential rental agreement shall include the following notice in the agreement or in an addendum to the agreement:NOTICE OF DOMESTIC ABUSE PROTECTIONS(1) As provided in section 106.50 (5m) (dm) of the Wisconsin statutes, a tenant has a defense to an eviction action if the tenant can prove that the landlord knew, or should have known, the tenant is a victim of domestic abuse, sexual assault, or stalking and that the eviction action is based on conduct related to domestic abuse, sexual assault, or stalking committed by either of the following:(a) A person who was not the tenant's invited guest.(b) A person who was the tenant's invited guest, but the tenant has done either of the following:1. Sought an injunction barring the person from the premises.2. Provided a written statement to the landlord stating that the person will no longer be an invited guest of the tenant and the tenant has not subsequently invited the person to be the tenant's guest.
- WIS. STAT. § 704.45(1): (1)  Except as provided in sub. (2), a landlord in a residential tenancy may not increase rent, decrease services, bring an action for possession of the premises, refuse to renew a lease or threaten any of the foregoing, if there is a preponderance of evidence that the action or inaction would not occur but for the landlord's retaliation against the tenant for doing any of the following:(a) Making a good faith complaint about a defect in the premises to an elected public official or a local housing code enforcement agency.(b) Complaining to the landlord about a violation of s. 704.07 or a local housing code applicable to the premises.(c) Exercising a legal right relating to residential tenancies.

## CORRECT — question 7604

- Jurisdiction: Colorado
- Question: Is the term 'Warrant of ejectment' used to refer to the order from the court to the authorities to remove a tenant?
- Gold answer: No
- Predicted answer: No
- Gold citations: COLO. REV. STAT. § 13-40-122(1)
- Retrieved citations: CO Code § 13-40-122 (2021), CO Code § 14-13.5-109 (2021), CO Code § 13-40-101 (2021), CO Code § 14-13-311 (2021), CO Code § 38-12-208 (2021), CO Code § 13-40-115 (2021), CO Code § 13-40-109 (2021), CO Code § 13-40-127 (2021), CO Code § 13-6-105 (2021), CO Code § 13-40-123 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under CO Code § 13-40-122 and § 13-40-115, the court issues a "writ of restitution" to the sheriff to remove a tenant, not a "warrant of ejectment."<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- COLO. REV. STAT. § 13-40-122(1): (1) No writ of restitution shall issue upon any judgment entered in any action under the provisions of this article out of any court until after the expiration of forty-eight hours from the time of the entry of such judgment; and such writs shall be executed by the officer having the same only in the daytime and between sunrise and sunset. Any writ of restitution governed by this section may be executed by the county sheriff's office in which the property is located by a sheriff, undersheriff, or deputy sheriff, as described in section 16-2.5-103 (1) or (2), C.R.S., while off duty or on duty at rates charged by the employing sheriff's office in accordance with section 30-1-104 (1)(gg), C.R.S.

## CORRECT — question 8092

- Jurisdiction: Nebraska
- Question: Is the term 'Execution for possession' used to refer to the order from the court to the authorities to remove a tenant?
- Gold answer: No
- Predicted answer: No
- Gold citations: NEB. REV. STAT. § 76-1446
- Retrieved citations: NE Code § 76-1446 (2021), NE Code § 24-232 (2021), NE Code § 25-21,230 (2021), NE Code § 25-21,220 (2021), NE Code § 25-1516 (2021), NE Code § 25-1926 (2021), NE Code § 25-21,234 (2021), NE Code § 25-1093.01 (2021), NE Code § 8-1116 (2021), NE Code § 25-2730 (2021)
- Any annotated statute retrieved: True
- Model response: Final answer: No
Reason: Under NE Code § 25-21,230, the court issues a "writ of execution" to command a constable or sheriff to remove a defendant and restore possession to the plaintiff.<turn|>

**Manual review:**

- Decisive statute text and citation:
- Is the model's reasoning supported?
- Failure category or correct-by-accident finding:
- Brief explanation:

**Annotated excerpts:**

- NEB. REV. STAT. § 76-1446: Trial of the action for possession shall be held not less than ten nor more than fourteen days after the issuance of the summons. The action shall be tried by the court without a jury. If the plaintiff serves the summons in the manner provided in section 76-1442.01, the action shall proceed as other actions for possession except that a money judgment shall not be granted for the plaintiff. If judgment is rendered against the defendant for the restitution of the premises, the court shall declare the forfeiture of the rental agreement, and shall, at the request of the plaintiff or his or her attorney, issue a writ of restitution, directing the constable or sheriff to restore possession of the premises to the plaintiff on a specified date not more than ten days after issuance of the writ of restitution. The plaintiff shall comply with the Disposition of Personal Property Landlord and Tenant Act and subsection (5) of section 76-1414 in the removal of personal property remaining on the premises at the time possession of the premises is restored.
