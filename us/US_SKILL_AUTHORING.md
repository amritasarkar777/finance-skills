# US Financial Services Skills Authoring Guide

> Jurisdiction-specific guidance for creating Skills covering US financial services regulations, compliance, and advisory practices.

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)

## US Regulatory Framework

### Primary Regulators

**SEC (Securities and Exchange Commission)**:
- Regulates investment advisers with $100M+ AUM (or state law requires)
- Investment Advisers Act of 1940
- Form ADV (Parts 1A, 2A, 2B), Form CRS

**FINRA (Financial Industry Regulatory Authority)**:
- Self-regulatory organization for broker-dealers
- Registration (Form U4/U5, CRD system)
- Continuing education (Regulatory Element, Firm Element)
- Rules: 2210 (communications), 3110 (supervision), 4530 (reporting)

**State Regulators**:
- Smaller investment advisers (under SEC threshold)
- State-registered investment adviser representatives
- Varies by state (blue sky laws)

**IRS (Internal Revenue Service)**:
- Tax code (IRC)
- Retirement accounts (401k, IRA, Roth, etc.)
- Revenue procedures (annual limit adjustments)

**CFP Board**:
- CFP® certification standards
- Code of Ethics and Standards of Conduct
- Financial Planning Practice Standards

**DOL (Department of Labor)**:
- ERISA (Employee Retirement Income Security Act)
- Fiduciary rule for retirement accounts
- Prohibited transaction exemptions

## US-Specific Terminology

Use consistent US terminology in Skills:

**Retirement accounts**:
- 401(k), 403(b), 457 (defined contribution plans)
- Traditional IRA, Roth IRA
- SEP IRA, SIMPLE IRA
- Rollover IRA
- Required Minimum Distribution (RMD)

**Tax-advantaged accounts**:
- Health Savings Account (HSA)
- 529 plan (education savings)
- Coverdell ESA
- Qualified Tuition Program (QTP)

**Social benefits**:
- Social Security (retirement, disability, survivor benefits)
- Medicare (Parts A, B, C, D, IRMAA)
- Medicaid

**Financial planning terms**:
- Modified Adjusted Gross Income (MAGI)
- Adjusted Gross Income (AGI)
- Taxable income
- Marginal vs effective tax rate
- Alternative Minimum Tax (AMT)

**Regulatory terms**:
- Registered Investment Adviser (RIA)
- Investment Adviser Representative (IAR)
- Broker-dealer (BD)
- Registered Representative (RR)
- Regulation Best Interest (Reg BI)
- Form CRS (Customer Relationship Summary)
- Accredited investor, Qualified purchaser

## US Annual Limits Pattern (2025)

Create centralized limits files that are updated annually.

**Example: current-limits-2025.md**

```markdown
# 2025 US Financial Planning Limits

**Last updated**: January 2025
**Source**: IRS Revenue Procedure 2024-40, SSA announcements

## Retirement Account Contribution Limits

### 401(k), 403(b), 457 Plans
- Employee elective deferrals: **$23,500**
- Age 50+ catch-up: **$7,500**
- Age 60-63 catch-up (SECURE 2.0): **$11,250** (starts 2025)
- Total contribution limit (employee + employer): **$70,000**
- Compensation limit: **$350,000**

### IRA (Traditional and Roth)
- Contribution limit: **$7,000**
- Age 50+ catch-up: **$1,000**
- Total for age 50+: **$8,000**

### Roth IRA Income Phaseouts (2025)
**Single filers**:
- Phaseout begins: $150,000
- Phaseout ends: $165,000

**Married filing jointly**:
- Phaseout begins: $236,000
- Phaseout ends: $246,000

## Required Minimum Distributions (SECURE 2.0)

**RMD Age**:
- Age 73: For those turning 72 after December 31, 2022
- Age 75: Starting January 1, 2033

**Penalty**: 25% of amount not withdrawn (reduced from 50%)

## Tax Brackets (2025)

### Single Filers
| Rate | Taxable Income |
|------|---------------|
| 10% | $0 - $11,925 |
| 12% | $11,926 - $48,475 |
| 22% | $48,476 - $103,350 |
| 24% | $103,351 - $197,300 |
| 32% | $197,301 - $250,525 |
| 35% | $250,526 - $626,350 |
| 37% | Over $626,350 |

### Married Filing Jointly
| Rate | Taxable Income |
|------|---------------|
| 10% | $0 - $23,850 |
| 12% | $23,851 - $96,950 |
| 22% | $96,951 - $206,700 |
| 24% | $206,701 - $394,600 |
| 32% | $394,601 - $501,050 |
| 35% | $501,051 - $751,600 |
| 37% | Over $751,600 |

## Social Security (2025)

**Maximum Taxable Earnings**: $176,100
**Earnings Test** (if claiming before FRA): $23,400
**Maximum Benefit at FRA** (age 67): $4,018/month

## Medicare (2025)

**Part B Standard Premium**: $185/month

### IRMAA Thresholds (2025)
| MAGI (Single) | MAGI (Married) | Part B Premium |
|---------------|----------------|----------------|
| ≤ $106,000 | ≤ $212,000 | $185 |
| $106,001 - $133,000 | $212,001 - $266,000 | $259 |
| $133,001 - $167,000 | $266,001 - $334,000 | $369 |
| $167,001 - $200,000 | $334,001 - $400,000 | $480 |
| $200,001 - $500,000 | $400,001 - $750,000 | $590 |
| > $500,000 | > $750,000 | $628 |

## Estate and Gift Tax (2025)
- Estate tax exemption: **$13,990,000** per person
- Annual gift exclusion: **$19,000** per recipient
- Tax rate: **40%** on amount over exemption

---

**Update annually**: November/December when IRS releases Revenue Procedure for next year
```

## Suitability Statement Examples

### US Reg BI Suitability Example

```markdown
BEST INTEREST RECOMMENDATION
Client: John Smith
Date: March 1, 2025
Representative: Mary Johnson, Registered Representative

RECOMMENDATION:
I recommend you invest $50,000 in the ABC Balanced Fund (60% stocks, 40% bonds) in your brokerage account.

WHY THIS IS IN YOUR BEST INTEREST:

Your Investment Profile:
You are 45 years old, have stable income ($120,000/year), and are saving for retirement at age 65. You indicated moderate risk tolerance and desire a balanced approach between growth and stability. You have 20 years until retirement and no near-term need for these funds.

How This Recommendation Meets Your Needs:
The ABC Balanced Fund provides exposure to both stocks (for growth) and bonds (for stability), matching your moderate risk tolerance. The 20-year time horizon until retirement is appropriate for this allocation. The fund's historical volatility (standard deviation 10%) aligns with your stated comfort with moderate fluctuations.

Alternatives Considered:
- Conservative bond fund: Would provide more stability but insufficient growth for 20-year horizon
- Aggressive stock fund: Would provide more growth potential but exceeds your risk tolerance
- Individual stocks: Would require active management and research time you indicated you don't have

Costs and Conflicts:
- Fund expense ratio: 0.60% annually
- My compensation: I receive commission of 3.5% upfront ($1,750 on this transaction)
- Conflict: I have financial incentive to recommend this transaction
- However, this recommendation is in your best interest based on your profile and goals

Risks:
- Portfolio value will fluctuate with market conditions
- Could lose money, especially in short-term
- No guarantee of returns
- 60% stock allocation means potential for 20-30% decline in bear markets

Questions? Please ask before proceeding. You should only proceed if you understand and are comfortable with this recommendation.

Client acknowledgment: _________________ Date: _______
Representative: _________________ Date: _______
```

### US RIA Fiduciary Suitability Example

```markdown
INVESTMENT RECOMMENDATION
Advisory Client: Sarah Martinez
Date: March 1, 2025
Adviser: Michael Chen, CFP®, Investment Adviser Representative

FIDUCIARY DISCLOSURE:
As your investment adviser, I have a fiduciary duty to act in your best interest at all times. This recommendation is based solely on your financial situation, objectives, and needs, not on any compensation I receive.

RECOMMENDATION:
I recommend investing $100,000 across a diversified portfolio of low-cost index funds as follows:
- 40% US Total Stock Market Index ($40,000)
- 20% International Stock Index ($20,000)
- 30% US Bond Index ($30,000)
- 10% Short-term Treasury/Cash ($10,000)

This creates a 60% stock / 40% bond allocation appropriate for your risk tolerance and 15-year time horizon to retirement.

WHY THIS IS SUITABLE:

Investment Objectives:
You seek long-term capital appreciation for retirement in 15 years (age 65), with moderate growth and moderate risk. You indicated willingness to accept portfolio volatility of 15-20% in exchange for long-term growth potential exceeding inflation by 3-4% annually. This allocation historically has achieved 6-7% long-term returns with 12-15% volatility, matching your objectives.

Risk Tolerance and Capacity:
You completed our risk assessment questionnaire indicating "moderate" risk tolerance (score: 55/100). You stated you would stay invested during a 20% market decline and would not need to access these funds for 15 years. Your financial capacity for loss is strong: annual income $180,000, emergency fund $50,000 (6 months expenses), no high-interest debt, and this represents 35% of total investable assets ($285,000 total). A 20% portfolio decline ($20,000 loss) would not impact your standard of living or financial security.

Financial Situation:
Annual income: $180,000 (stable employment, technology sector)
Monthly expenses: $8,000 (including $2,500 mortgage)
Assets: $285,000 investable assets, $450,000 home equity, $150,000 401(k)
Liabilities: $250,000 mortgage (15 years remaining)
You can afford this investment and bear potential losses without financial hardship.

Knowledge and Experience:
You have a bachelor's degree in business, 20 years professional experience, and have previously invested in employer 401(k) with target date funds. You understand basic investment concepts (stocks, bonds, diversification, volatility) and long-term investing principles. You expressed preference for passive index investing over active management.

Time Horizon:
15 years to planned retirement at age 65. This long time horizon is appropriate for 60% equity allocation and allows time to recover from market downturns.

INVESTMENT SELECTION RATIONALE:

Why Index Funds:
Low costs (expense ratios 0.03-0.10% vs 0.50-1.00% for active funds) mean more of your money stays invested and compounds over time. Over 15 years, the cost difference could exceed $15,000. Index funds provide broad diversification (thousands of holdings) and eliminate stock-specific risk. Research shows the majority of active managers underperform index funds over long periods after fees.

Why This Asset Allocation:
60/40 stock/bond allocation balances growth and stability for moderate risk tolerance. Historical data (1926-2024) shows 60/40 portfolio average return of 8.5% with maximum drawdown of 32% (2008-2009). This matches your stated risk tolerance and return objectives.

Specific Fund Selection:
- US Total Stock Market Index: Provides exposure to entire US market (3,000+ stocks), eliminating need to pick individual stocks or sectors
- International Stock Index: Provides geographic diversification (40+ countries), reduces US-only concentration risk
- US Bond Index: Provides stability and income, reduces overall portfolio volatility
- Short-term Treasury/Cash: Provides liquidity for rebalancing and emergency access if needed

These specific funds selected based on:
- Lowest expense ratios in category (0.03-0.06%)
- Broad diversification
- Tax efficiency (low turnover)
- Availability in your brokerage account

ALTERNATIVES CONSIDERED:

Alternative 1: Target Date 2040 Fund (single-fund solution)
- Pros: Simple, automatic rebalancing, professionally managed glide path
- Cons: Higher expense ratio (0.15% vs 0.04% weighted average for recommended portfolio), less control over asset allocation, less tax-efficient (more turnover)
- Why not selected: Higher costs over 15 years would reduce ending value by approximately $12,000

Alternative 2: Active Managed Funds
- Pros: Potential to outperform index
- Cons: Higher expense ratios (0.50-1.00%), majority underperform index long-term, higher tax costs from turnover
- Why not selected: Historical evidence shows difficulty of identifying persistent outperformers; costs reduce probability of success

Alternative 3: More Aggressive Allocation (80/20 or 100% stocks)
- Pros: Higher expected long-term returns
- Cons: Higher volatility (20-25% vs 12-15%), potential drawdowns exceeding 40%
- Why not selected: Exceeds your stated risk tolerance; you indicated 20% decline is maximum you're comfortable with

FEES AND COMPENSATION:

Management Fee: 1.00% annually ($1,000 on $100,000 in year 1)
Underlying Fund Expenses: 0.04% weighted average ($40 on $100,000)
Total Annual Cost: 1.04% ($1,040 on $100,000 in year 1)

My compensation: I receive 1.00% annual advisory fee. This is the same regardless of which funds I recommend, eliminating conflict of interest based on product selection. My only incentive is to help you achieve your financial goals so you remain a satisfied client.

No commissions, no transaction fees, no 12b-1 fees, no surrender charges.

RISKS AND IMPORTANT DISCLOSURES:

Market Risk:
- Stock portion (60%) will fluctuate with market conditions
- Historical worst 12-month period (2008-2009): -30% for 60/40 portfolio
- You could lose money, especially in short-term
- Past performance does not guarantee future results

Interest Rate Risk:
- Bond portion (40%) will decline in value if interest rates rise
- Short-term bonds minimize this risk but provide lower yields

Inflation Risk:
- If portfolio returns don't exceed inflation, purchasing power declines
- 60/40 allocation historically has exceeded inflation by 3-4% long-term

Concentration Risk:
- US holdings represent 70% of portfolio (US stocks 40% + US bonds 30%)
- US economic downturn would significantly impact portfolio
- Mitigated by 20% international diversification

Rebalancing:
We will review and rebalance portfolio at least annually. Rebalancing may trigger capital gains taxes in taxable account. Consider concentrating stocks in taxable account and bonds in tax-deferred accounts (401k/IRA) for tax efficiency.

Tax Considerations:
- This is a taxable brokerage account; you will owe taxes on dividends and capital gains annually
- Index funds are tax-efficient (low turnover) but will still generate some taxable events
- Estimated annual tax drag: 0.5-1.0% depending on your tax bracket
- Consider maximizing 401(k) and IRA contributions before additional taxable investing

IMPLEMENTATION PLAN:

1. Transfer $100,000 from savings account to brokerage account (3-5 business days)
2. Place buy orders for four funds in recommended allocation
3. Set up automatic dividend reinvestment
4. Schedule annual review meeting (March 2026)
5. I will monitor portfolio quarterly and contact you if rebalancing needed or if your circumstances change

ONGOING MONITORING:

As your fiduciary adviser, I will:
- Monitor portfolio performance quarterly
- Rebalance when allocations drift >5% from target
- Contact you for annual review and update financial plan
- Notify you of significant market events or changes to recommendations
- Update investment policy if your circumstances or objectives change

You should contact me if:
- Your income, expenses, or financial situation changes
- Your risk tolerance changes
- You have a major life event (marriage, divorce, birth, inheritance, job change)
- You need to withdraw funds
- You have any questions or concerns

ACKNOWLEDGMENT:

I have explained this recommendation to you and you have had opportunity to ask questions. You should only proceed if you:
- Understand the recommended investments and their risks
- Are comfortable with the potential for loss
- Agree this aligns with your investment objectives and risk tolerance
- Understand the fees and costs
- Have no remaining questions

Do you have any questions before we proceed?

Client signature: _________________ Date: _______
Adviser signature: _________________ Date: _______
```

## US Compliance Workflows

### Form ADV Annual Amendment Workflow

```markdown
## Form ADV Annual Amendment Workflow

Copy this checklist and track progress:

```
Form ADV Annual Amendment - Fiscal Year End: _______
- [ ] Step 1: Calculate regulatory AUM
- [ ] Step 2: Update Part 1A (Items 1, 5, 11)
- [ ] Step 3: CCO review (required before filing)
- [ ] Step 4: File Part 1A via IARD
- [ ] Step 5: Update Part 2A brochure
- [ ] Step 6: Deliver brochure to clients
- [ ] Step 7: Document completion
```

**Step 1: Calculate regulatory AUM**

Run AUM calculation script:

```bash
python scripts/calculate_aum.py \
  --as-of-date 2024-12-31 \
  --accounts accounts.csv \
  --output aum_calculation.json
```

**Regulatory AUM rules**:
- Include discretionary accounts (full value)
- Include non-discretionary accounts receiving ongoing advice
- Exclude one-time consulting clients
- Use market value as of fiscal year-end
- Subtract any liabilities for margin accounts

**Verification**: Calculated AUM must be within $10M of actual for reporting bracket.

**Step 2: Update Part 1A**

Access IARD system and update required items:

**Item 1 - Identifying Information**:
- Verify firm name, address (any changes?)
- Update AUM (from Step 1 calculation)

**Item 5 - Information About Your Advisory Business**:
- Update number of employees
- Update number of clients by type
- Material changes to business only

**Item 11 - Disclosure Information**:
- Any new criminal, civil, regulatory actions?
- Any new customer complaints or arbitrations?
- Check triggering events carefully

**Trigger events requiring Item 11 disclosure**:
- [ ] Criminal charge or conviction (financial crime)
- [ ] SEC, CFTC, or state regulator action
- [ ] SRO (FINRA, NFA) action
- [ ] Civil judicial action alleging fraud/fiduciary breach
- [ ] Customer complaint alleging damages >$5,000
- [ ] Bankruptcy petition
- [ ] Financial liens or judgments

**When in doubt, disclose and explain**. SEC prefers over-disclosure to omissions.

**Step 3: CCO Review (REQUIRED)**

Schedule CCO review meeting BEFORE filing. CCO must review:
- [ ] AUM calculation methodology and accuracy
- [ ] Item 5 counts match internal records
- [ ] Item 11 disclosure completeness (no missed events)
- [ ] Part 1A changes align with Part 2A updates

**Do not proceed to filing without CCO sign-off.**

**Step 4: File Part 1A via IARD**

1. Log into IARD system
2. Navigate to "Amendments" → "Annual Amendment"
3. Complete filing process
4. Download filed copy (PDF)
5. Record filing date and confirmation number

**Deadline**: 90 days after fiscal year-end
**Late filing**: State examinations often cite late Form ADV as deficiency

**Step 5: Update Part 2A Brochure**

Update client-facing brochure to match Part 1A:
- AUM (Item 4.A)
- Fees (Item 5 - if any changes)
- Disciplinary information (Item 9 - if any Item 11 events)
- Update "date of last annual update" on cover page

**Plain English requirement**: Part 2A must be written in plain English, not legalese or jargon.

**Step 6: Deliver Brochure to Clients**

Choose delivery method:
- **Option A**: Send updated brochure to all clients (proactive delivery)
- **Option B**: Send notice offering brochure (must send actual brochure if requested)

**Delivery methods**:
- Electronic delivery (if client consented to electronic delivery)
- Postal mail
- In-person delivery at annual review meeting

**Document delivery** (required records):
- Date of delivery
- Method of delivery
- List of clients who received brochure

**Step 7: Document Completion**

File in compliance records:
- [ ] Filed Form ADV Part 1A (PDF from IARD)
- [ ] AUM calculation worksheet
- [ ] CCO review notes and sign-off
- [ ] Updated Part 2A brochure (final version delivered)
- [ ] Client brochure delivery records
- [ ] Annual amendment checklist (this document, completed)

**Retention**: Maintain for 5 years from filing date (SEC Rule 204-2).

**Next annual amendment due**: [90 days after next fiscal year-end]
```

## US Calculation Scripts - Best Practices

### Retirement Needs Calculator Example

See the main guide for the complete Python script example. Key US-specific considerations:

**Social Security Integration**:
```python
def calculate_with_social_security(
    retirement_income_need,
    social_security_benefit,
    portfolio_value_required
):
    """
    Adjust portfolio need based on Social Security benefit.

    Note: SS benefits are taxable (50-85% depending on income).
    Use after-tax SS benefit in calculation.
    """
    # Estimate tax on Social Security (conservative: 85% taxable)
    ss_taxable_portion = social_security_benefit * 0.85
    estimated_tax = ss_taxable_portion * 0.22  # Assume 22% bracket
    after_tax_ss = social_security_benefit - estimated_tax

    # Reduce portfolio income need by after-tax SS
    portfolio_income_needed = retirement_income_need - after_tax_ss

    # Recalculate required portfolio value
    # Using 4% withdrawal rate
    required_portfolio = portfolio_income_needed / 0.04

    return {
        "gross_ss_benefit": social_security_benefit,
        "after_tax_ss_benefit": after_tax_ss,
        "portfolio_income_needed": portfolio_income_needed,
        "required_portfolio_value": required_portfolio
    }
```

**IRMAA Cliff Analysis**:
```python
def check_irmaa_impact(magi, conversion_amount, irmaa_thresholds_2025):
    """
    Check if Roth conversion triggers IRMAA surcharge.

    IRMAA is based on MAGI from 2 years prior.
    2025 Medicare premiums based on 2023 tax return.
    """
    current_magi = magi
    projected_magi = magi + conversion_amount

    # 2025 IRMAA thresholds (single)
    thresholds = [
        (106000, 0),      # Standard premium
        (133000, 74),     # +$74/month
        (167000, 184),    # +$184/month
        (200000, 295),    # +$295/month
        (500000, 405),    # +$405/month
        (float('inf'), 443)  # +$443/month (highest tier)
    ]

    def get_irmaa_surcharge(income):
        for threshold, surcharge in thresholds:
            if income <= threshold:
                return surcharge
        return thresholds[-1][1]

    current_surcharge = get_irmaa_surcharge(current_magi)
    projected_surcharge = get_irmaa_surcharge(projected_magi)

    annual_increase = (projected_surcharge - current_surcharge) * 12

    return {
        "current_magi": current_magi,
        "projected_magi": projected_magi,
        "current_irmaa_surcharge": current_surcharge,
        "projected_irmaa_surcharge": projected_surcharge,
        "annual_cost_increase": annual_increase,
        "crossed_threshold": projected_surcharge > current_surcharge,
        "warning": f"Conversion triggers IRMAA increase of ${annual_increase}/year" if projected_surcharge > current_surcharge else None
    }
```

## Common US Regulatory Deficiencies

Based on SEC and FINRA examination findings:

### Form ADV Common Deficiencies

**AUM Calculation Errors**:
- Including assets for which firm has no discretion
- Counting one-time financial planning clients
- Inconsistent calculation methods
- Not using regulatory assets (market value)

**Item 11 Disclosure Failures**:
- Missing criminal charges or convictions
- Omitting state regulator actions
- Failing to disclose customer complaints meeting threshold
- Not updating when events occur (waiting until annual amendment)

**Part 2A Brochure Issues**:
- Not written in plain English
- Conflicting information between Part 1A and Part 2A
- Vague fee disclosure ("fees are negotiable" without ranges)
- Missing required items (disciplinary history, material conflicts)

### Reg BI Common Deficiencies

**Disclosure Obligation Failures**:
- Form CRS not delivered at or before first recommendation
- Conflicts of interest not prominently disclosed
- Incentive compensation structure not explained

**Care Obligation Failures**:
- Recommending unsuitable products
- Failing to understand product features and risks
- Not considering alternatives
- Inadequate due diligence on complex products

**Conflict Mitigation Failures**:
- Failing to identify conflicts (proprietary products, higher commissions)
- No policies to mitigate conflicts
- Inadequate disclosure when mitigation not possible

### Supervision Deficiencies (FINRA Rule 3110)

**Written Supervisory Procedures**:
- Procedures not reasonably designed for business
- Not updated for new products or regulations
- Missing specific procedures for high-risk activities

**Supervisory Reviews**:
- Insufficient review of correspondence (emails)
- Inadequate trade surveillance
- No review of outside business activities
- Missing branch office inspections

## Resources

### US Regulatory Sources

- **SEC**: [www.sec.gov](https://www.sec.gov)
  - Investment Advisers Act: [IA Act of 1940](https://www.sec.gov/about/laws/iaa40.pdf)
  - Form ADV Instructions: [Part 1A](https://www.sec.gov/files/formadv-partia.pdf), [Part 2A](https://www.sec.gov/files/form-adv-part-2a.pdf)
  - IARD System: [www.iard.com](https://www.iard.com)

- **FINRA**: [www.finra.org](https://www.finra.org)
  - FINRA Manual: [www.finra.org/rules-guidance/rulebooks](https://www.finra.org/rules-guidance/rulebooks/finra-rules)
  - CRD System: [www.finra.org/crd](https://www.finra.org/registration-exams-ce/classic-crd)

- **IRS**: [www.irs.gov](https://www.irs.gov)
  - Retirement Plans: [IRS Retirement Topics](https://www.irs.gov/retirement-plans)
  - Revenue Procedures: [Annual limit updates](https://www.irs.gov/retirement-plans/cola-increases-for-dollar-limitations-on-benefits-and-contributions)

- **CFP Board**: [www.cfp.net](https://www.cfp.net)
  - Code of Ethics: [Standards of Conduct](https://www.cfp.net/ethics/code-of-ethics-and-standards-of-conduct)
  - Practice Standards: [Financial Planning Process](https://www.cfp.net/ethics/practice-standards-for-the-financial-planning-process)

- **Social Security**: [www.ssa.gov](https://www.ssa.gov)
  - Benefits Calculator: [Retirement Estimator](https://www.ssa.gov/benefits/retirement/estimator.html)
  - COLA Announcements: [Cost of Living Adjustments](https://www.ssa.gov/cola/)

- **Medicare**: [www.medicare.gov](https://www.medicare.gov)
  - IRMAA: [Medicare Costs](https://www.medicare.gov/your-medicare-costs)

---

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)
