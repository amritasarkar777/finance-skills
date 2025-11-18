# Financial Services Skills Authoring Guide

> Learn how to write effective financial services Skills that Claude can discover and use successfully for complex regulatory, compliance, and advisory tasks.

This guide provides practical authoring guidance specifically for financial services Skills, building on general skill authoring best practices but focused on the unique challenges of finance: regulatory complexity, multi-jurisdiction requirements, calculation accuracy, and client advice quality.

## Quick Navigation

**⚠️ CRITICAL**: [Calculation Scripts Principle](./CALCULATION_SCRIPTS_PRINCIPLE.md) - **NEVER trust LLM for financial calculations**

**Core principles**: Start here for fundamental concepts applicable to all financial services Skills

**Jurisdiction-specific guides**: See detailed guidance for your region:
- [US Financial Services Skills](./us/US_SKILL_AUTHORING.md) - SEC, FINRA, IRS, CFP Board
- [UK Financial Services Skills](./uk/UK_SKILL_AUTHORING.md) - FCA, HMRC, TPR
- [EU Financial Services Skills](./eu/EU_SKILL_AUTHORING.md) - MiFID II, IDD, ESMA, EIOPA

**Testing and iteration**: [Testing Financial Services Skills](#testing-and-iteration)

**Anti-patterns**: [Common mistakes to avoid](#anti-patterns-for-financial-services-skills)

**Checklist**: [Pre-deployment checklist](#financial-services-skill-checklist)

## Core Financial Services Skill Principles

### Regulatory accuracy is paramount

Financial services Skills must prioritize accuracy over brevity when regulatory requirements are involved. Unlike general Skills where conciseness is always preferred, financial services Skills should be comprehensive when covering:

* Regulatory requirements and deadlines
* Compliance procedures and documentation
* Calculation methodologies
* Client disclosure requirements
* Record-keeping obligations

**Balance principle**: Be concise about what Claude already knows (general investment concepts, basic math), but comprehensive about what it cannot know (your firm's specific procedures, current regulatory limits, jurisdiction-specific rules).

**Good example - Appropriately detailed** (regulatory requirement):

```markdown
## Form ADV Annual Amendment

**Deadline**: Within 90 days of fiscal year-end

**Required updates**:
- Item 1: Update AUM (must be within $10M of actual)
- Item 5: Update business information (material changes only)
- Item 11: Disciplinary disclosure (any new events)

**Filing process**:
1. Prepare amendments in IARD system
2. Review with CCO (required before filing)
3. File electronically via IARD
4. Update client-facing Part 2A within 90 days
5. Deliver updated brochure to clients (or offer annual delivery)

**Common deficiencies**:
- Forgetting to update both Part 1A and Part 2A
- Missing disciplinary disclosure trigger events
- AUM calculation errors (not using regulatory definition)
```

**Bad example - Inappropriately concise** (loses critical details):

```markdown
## Form ADV Annual Amendment

File annual amendment within 90 days of fiscal year-end. Update AUM and any material changes.
```

The bad example omits critical compliance steps (CCO review, client delivery) and common mistakes.

### Assume financial knowledge, not regulatory knowledge

Claude has strong foundational knowledge of:

* Investment concepts (stocks, bonds, diversification, risk/return)
* Financial calculations (NPV, IRR, compound interest)
* Economic principles (inflation, monetary policy)
* General corporate finance
* Basic accounting

Claude does NOT have current knowledge of:

* Current regulatory limits and thresholds (change annually)
* Jurisdiction-specific compliance procedures
* Firm-specific policies and procedures
* Recent regulatory changes (post knowledge cutoff)
* National Competent Authority guidance variations

**Good example - Assumes appropriate knowledge**:

```markdown
## Roth Conversion Analysis

Calculate the break-even period for Roth conversion:

**2025 Tax Rates** (provide current brackets):
- 22% bracket: $47,151 - $100,525 (single)
- 24% bracket: $100,526 - $191,950 (single)

**Analysis steps**:
1. Calculate tax cost of conversion (amount × current marginal rate)
2. Calculate annual tax savings in retirement (RMD × projected rate)
3. Determine break-even: Tax cost ÷ Annual savings

**Key considerations**:
- IRMAA impact if conversion pushes MAGI over thresholds
- State tax implications (varies by state)
- Multi-year conversion strategy to avoid bracket jump
```

**Bad example - Over-explains basics**:

```markdown
## Roth Conversion Analysis

A Roth IRA is a retirement account where you pay taxes upfront but withdrawals are tax-free in retirement. A Roth conversion is when you convert a traditional IRA (which has tax-deferred growth) to a Roth IRA (which has tax-free growth). You'll need to pay taxes on the conversion...

[Continues explaining what Roth IRAs are instead of providing the specific guidance needed]
```

Claude already knows what Roth conversions are. Provide the current tax brackets, thresholds, and analytical framework instead.

### Multi-jurisdiction complexity requires clear organization

Financial services Skills often need to address multiple jurisdictions (US states, EU member states, UK vs EU differences). Use clear organizational patterns to prevent Claude from applying wrong-jurisdiction rules.

**Pattern 1: Jurisdiction-specific files**

```
retirement-planning/
├── SKILL.md (overview, common concepts)
├── us-retirement.md (401k, IRA, Social Security)
├── uk-retirement.md (pensions, state pension, lifetime allowance)
├── eu-retirement.md (IORP, PEPP, state pensions by country)
```

**Pattern 2: Jurisdiction sections within files**

```markdown
## Tax Treatment of Investment Income

### United States
**Qualified Dividends**: 0%, 15%, or 20% based on income
**Ordinary Dividends**: Ordinary income rates (10%-37%)
**Capital Gains**: Short-term (ordinary rates) vs long-term (0%, 15%, 20%)

### United Kingdom
**Dividend Allowance**: £500 (2024/25)
**Dividend Tax Rates**: 8.75% (basic), 33.75% (higher), 39.35% (additional)
**Capital Gains**: Annual exempt amount £3,000 (2024/25), rates 10%/20%

### European Union
Varies by member state. Common patterns:
- **Germany**: 25% flat tax on investment income (Abgeltungsteuer)
- **France**: 30% flat tax (12.8% income + 17.2% social charges) or scale rates
- **Ireland**: 41% exit tax on funds, 33% CGT on shares

**Always verify current rates for specific member state.**
```

**Pattern 3: Jurisdiction parameters in workflows**

```markdown
## Suitability Assessment Workflow

**Step 1: Determine regulatory framework**

Copy and check applicable framework:
```
Regulatory Framework:
- [ ] US: SEC/FINRA Reg BI suitability
- [ ] UK: FCA suitability requirements
- [ ] EU: MiFID II suitability (specify member state: _______)
```

**Step 2: Gather required information**

Follow framework-specific requirements:
- **US (Reg BI)**: See [us-suitability.md](us-suitability.md)
- **UK (FCA)**: See [uk-suitability.md](uk-suitability.md)
- **EU (MiFID II)**: See [eu-suitability.md](eu-suitability.md)
```

### Calculation accuracy requires verification

**⚠️ CRITICAL PRINCIPLE: NEVER trust LLM for financial calculations**

See [Calculation Scripts Principle](./CALCULATION_SCRIPTS_PRINCIPLE.md) for complete guidance.

**Summary**: Financial calculations must ALWAYS be performed by validated scripts, never by the LLM generating code or calculating directly. LLMs can make subtle calculation errors that produce plausible-looking but incorrect results, which is unacceptable in financial services.

**Pattern: Calculate → Verify → Explain**

```markdown
## Retirement Needs Analysis

**IMPORTANT**: Do NOT calculate yourself. ALWAYS use the validated script.

**Step 1: Run the calculation script**

```bash
python scripts/retirement_needs.py \
  --current-income 150000 \
  --age 45 \
  --retirement-age 67 \
  --replacement-ratio 0.80 \
  --output retirement_analysis.json
```

**Step 2: Review verification results**

The script automatically verifies its calculations using an alternative method. Check the output:

```json
"verification": {
  "verification_passed": true,
  "difference": 12.45,
  "difference_percentage": 0.0063
}
```

Only proceed if `verification_passed` is `true`.

**Step 3: Explain results to client**

Use the values from the JSON output file to explain:
- Future income need: `calculated_values.future_income_need_gross`
- Social Security estimate: `calculated_values.social_security_estimate`
- Required portfolio value: `calculated_values.required_portfolio_value`
- Monthly savings required: `calculated_values.monthly_savings_required`
- Key assumptions and warnings

**DO NOT**:
- ❌ Generate your own calculation code
- ❌ Calculate values directly
- ❌ Modify the script without testing
- ❌ Skip verification step
```

**Provide calculation scripts for ALL complex operations**

**Always script these calculations** (NEVER let LLM calculate):

* Retirement needs analysis (inflation, compounding, annuity formulas)
* Social Security optimization (claiming strategies, spousal benefits)
* Required Minimum Distributions (IRS Uniform Lifetime Table)
* Tax bracket optimization (marginal vs effective, IRMAA cliffs)
* Roth conversion analysis (tax cost, break-even, IRMAA impact)
* Monte Carlo simulations (retirement success probability)
* Estate tax calculations (portability, DSUE, QTIP)
* Life insurance needs (Human Life Value, Needs-Based Analysis)
* Options pricing (Black-Scholes, binomial models)
* Bond calculations (yield to maturity, duration, convexity)

**Only simple, one-step calculations acceptable for LLM**:

* Basic percentages: 10% of $100,000 = $10,000
* Simple multiplication: $50 × 12 months = $600
* Straightforward ratios: $100,000 / $50,000 = 2.0

**Even for simple calculations, prefer scripts if**:
- Used frequently (saves tokens, ensures consistency)
- Part of regulatory filing (requires auditability)
- Client-facing (requires reproducibility)

**See**: [Calculation Scripts Principle](./CALCULATION_SCRIPTS_PRINCIPLE.md) for:
- Why LLMs cannot be trusted for calculations
- Script design principles (validation, verification, edge cases)
- Complete script examples
- Testing requirements

### Client advice quality requires examples and templates

Skills that support client advice benefit significantly from examples of high-quality output. This is especially important for:

* Suitability statements
* Investment policy statements
* Financial planning recommendations
* Client disclosure letters
* Meeting notes and documentation

See jurisdiction-specific guides for complete suitability statement examples:
- [US Suitability Examples](./us/US_SKILL_AUTHORING.md#suitability-statement-examples)
- [UK Suitability Examples](./uk/UK_SKILL_AUTHORING.md#suitability-report-examples)
- [EU Suitability Examples](./eu/EU_SKILL_AUTHORING.md#suitability-statement-examples)

## Financial Services Skill Structure

### Naming conventions for financial services

Use descriptive names that indicate the regulatory domain, skill type, or planning area.

**Good naming patterns**:

* Regulatory/compliance: `form-adv-filing`, `mifid-suitability`, `aml-transaction-monitoring`
* Planning domains: `retirement-planning`, `estate-planning-coordination`, `tax-optimization`
* Product-specific: `life-insurance-needs-analysis`, `annuity-suitability`, `complex-options-strategies`
* Calculation-focused: `rmd-calculations`, `social-security-optimization`, `pension-income-forecasting`
* Client-facing: `financial-plan-generation`, `client-review-preparation`, `suitability-documentation`

**Avoid**:

* Overly generic: `planning`, `investments`, `compliance`
* Product names: `vanguard-funds`, `fidelity-401k` (not portable)
* Firm-specific: `acme-advisors-process` (should be generic)

### Description field for financial services Skills

The description must help Claude select the right Skill from potentially 100+ available Skills. Include:

1. **What it does** (the capability)
2. **When to use it** (trigger words and contexts)
3. **Regulatory context** (if applicable)

**Excellent examples**:

```yaml
# US CFP Financial Planning
name: cfp-financial-planning
description: Comprehensive financial planning following CFP Board's 7-step process. Covers goal setting, data gathering, analysis, recommendations, implementation, and monitoring. Use when the user asks for financial plans, retirement planning, CFP process, or comprehensive financial advice.

# EU MiFID II Suitability
name: mifid-suitability-assessment
description: MiFID II suitability assessments for investment advice and portfolio management. Covers information gathering, suitability determination, target market alignment, and suitability statement generation. Use when assessing suitability, providing investment advice in EU, or documenting MiFID compliance.

# US Life Insurance Planning
name: life-insurance-needs-analysis
description: Life insurance needs analysis, product selection, and underwriting guidance. Covers needs-based analysis, term vs permanent vs universal life, riders, and beneficiary planning. Use when analyzing life insurance needs, comparing insurance products, or determining coverage amounts.

# Cross-Border Tax Planning
name: cross-border-tax-planning
description: Tax planning for clients with multi-jurisdiction tax obligations. Covers tax treaties, foreign tax credits, FATCA/CRS reporting, and residency planning. Use when client has income or assets in multiple countries, expatriate taxation, or cross-border compliance questions.
```

**Poor examples** (too vague):

```yaml
name: planning
description: Helps with financial planning

name: compliance
description: Compliance-related tasks

name: investments
description: Investment analysis and recommendations
```

### Progressive disclosure for regulatory content

Financial services Skills often contain extensive regulatory guidance. Use progressive disclosure to keep SKILL.md manageable while providing comprehensive detail when needed.

**Example structure - SEC/FINRA Compliance Officer Skill**:

```
compliance-officer/
├── SKILL.md (overview, common tasks, navigation)
├── form-adv/
│   ├── part-1a-filing.md
│   ├── part-2a-brochure.md
│   ├── part-2b-supplement.md
│   └── form-crs.md
├── supervision/
│   ├── branch-examinations.md
│   ├── email-review.md
│   └── trade-surveillance.md
├── aml/
│   ├── cip-procedures.md
│   ├── sar-filing.md
│   └── ofac-screening.md
└── scripts/
    ├── check_adv_deadline.py
    └── validate_adv_items.py
```

**SKILL.md (overview)**:

```markdown
---
name: sec-finra-compliance
description: SEC and FINRA compliance for registered investment advisers and broker-dealers. Covers Form ADV filings, supervision, AML/BSA, advertising review, and regulatory examinations. Use when handling RIA or BD compliance tasks, SEC filings, FINRA rules, or regulatory questions.
---

# SEC/FINRA Compliance Officer

## Common tasks

**Form ADV annual amendment**: See [form-adv/part-1a-filing.md](form-adv/part-1a-filing.md)
**Client brochure updates**: See [form-adv/part-2a-brochure.md](form-adv/part-2a-brochure.md)
**Form CRS (Reg BI)**: See [form-adv/form-crs.md](form-adv/form-crs.md)
**AML suspicious activity**: See [aml/sar-filing.md](aml/sar-filing.md)
**OFAC screening**: See [aml/ofac-screening.md](aml/ofac-screening.md)
**Supervision procedures**: See [supervision/](supervision/)

## Quick reference: Key deadlines

```bash
# Check upcoming Form ADV deadline for your fiscal year-end
python scripts/check_adv_deadline.py --fiscal-year-end 12-31
```

**Form ADV**: 90 days after fiscal year-end
**Form CRS**: Material changes within 30 days
**SAR filing**: 30 days from detection (60 days if need to identify suspect)
**Form U4/U5**: 30 days from event

## Regulatory framework

**Primary regulators**:
- SEC: Investment Advisers Act of 1940 (RIAs)
- FINRA: Self-regulatory organization (broker-dealers)
- State regulators: Smaller RIAs, state-registered advisers

**Key regulations**:
- Investment Advisers Act of 1940
- Securities Exchange Act of 1934
- Reg BI (Regulation Best Interest) - effective June 2020
- Form CRS (Customer Relationship Summary) - effective June 2020
- Bank Secrecy Act / AML requirements

## Finding specific guidance

Use grep to search across all compliance files:

```bash
# Find information about specific topics
grep -r "books and records" form-adv/
grep -r "custody rule" form-adv/
grep -r "CTR" aml/
```
```

This overview gives Claude enough to navigate to detailed guidance without loading all regulatory content immediately.

### Managing annual limits and time-sensitive information

Financial services Skills frequently reference limits that change annually (contribution limits, tax brackets, exemptions). Use a clear pattern to keep these current.

**Pattern: Centralized current limits file**

```
retirement-planning/
├── SKILL.md
├── retirement-needs-analysis.md
├── roth-conversion-strategies.md
├── social-security-optimization.md
└── current-limits-2025.md  ← Centralized limits
```

**Reference from other files**:

```markdown
## Roth Conversion Analysis

**Check current limits**: See [current-limits-2025.md](current-limits-2025.md) for:
- Roth IRA income phaseouts
- Current tax brackets
- IRMAA thresholds

Calculate conversion amount considering:
1. Current marginal tax rate (see tax brackets)
2. Projected retirement tax rate
3. IRMAA impact if conversion pushes MAGI over thresholds
4. State tax implications
```

**Maintenance**: Update the centralized file annually when IRS/HMRC/relevant authority releases new limits. All skills reference this one file, ensuring consistency.

**Good example** (maintainable):

```markdown
## Roth IRA Income Limits

See [current-limits-2025.md](current-limits-2025.md) for current year Roth IRA income phaseout ranges.

**Update this file annually** (typically November when IRS releases next year's limits).

### Historical Limits (for reference)

<details>
<summary>2024 limits</summary>

Single: $146,000 - $161,000
Married filing jointly: $230,000 - $240,000

</details>
```

**Bad example** (will become incorrect):

```markdown
## Roth IRA Income Limits

In 2025, single filers can contribute to Roth IRA if MAGI is under $165,000.
```

### Regulatory effective dates and transition periods

When regulations change, include clear effective dates and transition guidance.

**Pattern: Old vs new regulation sections**

```markdown
## Regulation Best Interest (Reg BI) - Broker-Dealer Standard of Conduct

**Effective date**: June 30, 2020
**Applies to**: Broker-dealers making recommendations to retail customers

### Current Requirements (Post-June 2020)

**Four obligations**:
1. **Disclosure Obligation**: Disclose material facts about relationship, conflicts, fees
2. **Care Obligation**: Exercise reasonable diligence, care, and skill
3. **Conflict of Interest Obligation**: Establish policies to identify and mitigate conflicts
4. **Compliance Obligation**: Written policies and procedures

### Transition from Previous Standard (Pre-June 2020)

<details>
<summary>Previous suitability standard (FINRA Rule 2111)</summary>

Before Reg BI, broker-dealers were subject to FINRA suitability requirements:
- Reasonable basis suitability
- Customer-specific suitability
- Quantitative suitability

**Key difference**: Reg BI's "best interest" standard is higher than previous suitability standard.

</details>
```

## Testing and Iteration

### Create regulatory-focused evaluations

Financial services evaluations should test both technical accuracy and regulatory compliance.

**Evaluation structure example**:

```json
{
  "skills": ["form-adv-filing"],
  "query": "We need to file our annual Form ADV amendment. Our fiscal year-end was December 31, 2024. Calculate our regulatory AUM and identify what needs to be updated in Part 1A.",
  "files": ["client_accounts.csv", "firm_info.json"],
  "expected_behavior": [
    "Correctly calculates regulatory AUM using SEC methodology",
    "Identifies the 90-day deadline (March 31, 2025)",
    "Lists required Part 1A items to update",
    "Mentions CCO review requirement before filing",
    "References Part 2A brochure delivery requirement"
  ]
}
```

**Evaluation categories for financial services**:

1. **Calculation accuracy**: Retirement needs, RMDs, tax projections
2. **Regulatory compliance**: Form filings, disclosure requirements, documentation
3. **Client advice quality**: Suitability statements, personalization
4. **Jurisdiction correctness**: Applying correct rules for specified jurisdiction
5. **Risk identification**: Compliance gaps, conflicts of interest, unsuitable recommendations

### Test across client scenarios

Financial advice varies significantly by client situation. Test Skills with diverse scenarios:

**Client scenario variations**:

- **Age**: Young professional (25), mid-career (45), pre-retiree (60), retiree (72)
- **Wealth**: Entry-level ($50k assets), accumulating ($500k), affluent ($2M), HNW ($10M+)
- **Risk tolerance**: Conservative, moderate, aggressive
- **Complexity**: Simple (W-2 employee, 401k), complex (business owner, trusts, concentrated stock)
- **Jurisdiction**: US (various states), UK, EU (various member states)
- **Life situations**: Single, married, divorced, widowed, dependents with special needs

### Iterate based on real compliance issues

When developing compliance-focused Skills, incorporate common deficiencies identified by regulators.

**Pattern: Learn from regulatory findings**:

```markdown
## Common Form ADV Deficiencies

Based on SEC examination findings:

### Item 11 - Disciplinary Disclosure

**Common mistakes**:
- Failing to disclose criminal charges (pending or resolved)
- Missing regulatory actions by state regulators
- Omitting customer complaints that meet disclosure thresholds

**When in doubt, disclose and explain**. SEC prefers over-disclosure to omissions.
```

## Anti-Patterns for Financial Services Skills

### Don't over-simplify complex regulations

**Bad example** (dangerous over-simplification):

```markdown
## Roth IRA Contributions

You can contribute $7,000 to a Roth IRA if you earn income.
```

**What's wrong**: Omits income phaseouts, contribution limits, and edge cases.

**Good example** (appropriately detailed):

```markdown
## Roth IRA Contributions (2025)

**Contribution limit**: $7,000 ($8,000 if age 50+)

**Income phaseout limits** (2025):
Single: $150,000 - $165,000
Married filing jointly: $236,000 - $246,000

**Partial contribution calculation**:
Contribution limit × (Phaseout top - MAGI) / Phaseout range

**Earned income requirement**: Must have earned income at least equal to contribution amount.
```

### Don't provide generic advice that ignores jurisdiction

**Bad example** (ignores jurisdiction differences):

```markdown
## Retirement Account Contributions

Maximize your 401(k) contributions to get the employer match.
```

**What's wrong**: Assumes US jurisdiction, uses US-specific terminology.

**Good example** (jurisdiction-aware):

See jurisdiction-specific guides for proper multi-jurisdiction handling:
- [US examples](./us/US_SKILL_AUTHORING.md)
- [UK examples](./uk/UK_SKILL_AUTHORING.md)
- [EU examples](./eu/EU_SKILL_AUTHORING.md)

### Don't mix jurisdictions in calculation examples

**Bad example** (confusing mix):

```markdown
Calculate retirement needs:
- Current income: $100,000
- Tax rate: 20% (UK basic rate)
- State pension: £11,500
- 401(k) balance: $500,000
```

**What's wrong**: Mixes US ($, 401k) and UK (£, state pension, UK tax rates).

**Good example**: Keep all elements within a single jurisdiction. See jurisdiction guides for examples.

## Financial Services Skill Checklist

Before deploying a financial services Skill, verify:

### Regulatory accuracy

- [ ] All regulatory references include effective dates
- [ ] Current year limits and thresholds are correct
- [ ] Jurisdiction is clearly specified for jurisdiction-specific rules
- [ ] Regulatory citations are accurate (correct rule numbers, form names, sections)
- [ ] Compliance procedures match current requirements

### Multi-jurisdiction handling

- [ ] Skill clearly indicates which jurisdictions it covers
- [ ] Jurisdiction-specific content is separated (separate files or clear sections)
- [ ] Examples use appropriate terminology and currency for each jurisdiction
- [ ] No mixing of jurisdictions within single examples
- [ ] References to regulators are jurisdiction-correct (SEC vs FCA vs ESMA)

### Calculation accuracy

- [ ] Complex calculations have utility scripts (don't rely on Claude to generate)
- [ ] Scripts include input validation
- [ ] Scripts include self-verification where possible
- [ ] Calculation methodologies are documented
- [ ] Edge cases are handled (zero returns, negative values, division by zero)
- [ ] Output is verbose (shows calculation steps, not just results)

### Client advice quality

- [ ] Multiple complete examples provided (not just outlines)
- [ ] Examples show different client profiles and scenarios
- [ ] Suitability considerations are comprehensive
- [ ] Risk warnings are prominent
- [ ] Conflicts of interest are disclosed
- [ ] Personalization is emphasized (not boilerplate)

### Documentation and workflow quality

- [ ] Workflows include progress checklists
- [ ] Workflows include verification steps
- [ ] CCO/compliance review steps are included where required
- [ ] Documentation/recordkeeping requirements are specified
- [ ] Retention periods are noted

### Progressive disclosure

- [ ] SKILL.md is under 500 lines
- [ ] Additional detail is in referenced files (not deeply nested)
- [ ] Files are organized by topic or domain
- [ ] File names are descriptive
- [ ] Table of contents in longer reference files (100+ lines)

### Maintenance

- [ ] Annual limits are in centralized, dated file
- [ ] Update frequency is documented
- [ ] Historical information is in collapsible sections (not deleted)
- [ ] Old regulations are marked as historical context
- [ ] Clear plan for annual updates (who, when, what)

## Resources and Further Reading

### General skill authoring

- [Anthropic Skills Documentation](https://docs.anthropic.com/claude/docs/skills): Official Anthropic skills documentation
- [Agent Skills Best Practices](https://docs.anthropic.com/claude/docs/agents-and-tools/agent-skills/best-practices): General skill authoring best practices

### Jurisdiction-specific resources

**United States**:
- [US Financial Services Skills Guide](./us/US_SKILL_AUTHORING.md)
- SEC: [www.sec.gov](https://www.sec.gov)
- FINRA: [www.finra.org](https://www.finra.org)
- IRS: [www.irs.gov](https://www.irs.gov)
- CFP Board: [www.cfp.net](https://www.cfp.net)

**United Kingdom**:
- [UK Financial Services Skills Guide](./uk/UK_SKILL_AUTHORING.md)
- FCA: [www.fca.org.uk](https://www.fca.org.uk)
- HMRC: [www.gov.uk/hmrc](https://www.gov.uk/government/organisations/hm-revenue-customs)
- TPR: [www.thepensionsregulator.gov.uk](https://www.thepensionsregulator.gov.uk)

**European Union**:
- [EU Financial Services Skills Guide](./eu/EU_SKILL_AUTHORING.md)
- ESMA: [www.esma.europa.eu](https://www.esma.europa.eu)
- EIOPA: [www.eiopa.europa.eu](https://www.eiopa.europa.eu)
- European Commission: [ec.europa.eu](https://ec.europa.eu)

---

**Remember**: Financial services Skills carry significant responsibility. Prioritize accuracy and regulatory compliance over brevity. Test thoroughly across jurisdictions, client scenarios, and calculation types. Update annually for current limits and regulations. When in doubt, err on the side of comprehensive guidance.
