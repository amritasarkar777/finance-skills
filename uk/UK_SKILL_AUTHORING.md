# UK Financial Services Skills Authoring Guide

> Jurisdiction-specific guidance for creating Skills covering UK financial services regulations, compliance, and advisory practices.

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)

## Quick Navigation

**⚠️ CRITICAL**: [Calculation Scripts Principle](../CALCULATION_SCRIPTS_PRINCIPLE.md) - **NEVER trust LLM for financial calculations**

**📁 UK Calculation Scripts**: [scripts/README.md](scripts/README.md) - Pension needs, tax, ISA calculations

## UK Regulatory Framework

### Primary Regulators

**FCA (Financial Conduct Authority)**:
- Regulates financial services firms and markets
- FCA Handbook (COBS, CASS, SUP, etc.)
- Senior Managers & Certification Regime (SM&CR)
- Consumer Duty (effective July 2023)

**PRA (Prudential Regulation Authority)**:
- Prudential regulation of banks, insurers, investment firms
- Part of Bank of England
- Capital adequacy, solvency requirements

**TPR (The Pensions Regulator)**:
- Regulates workplace pensions
- Auto-enrolment compliance
- Scheme governance and administration

**HMRC (HM Revenue & Customs)**:
- Tax administration
- Pension schemes (registered status, lifetime allowance)
- ISA regulations

**FOS (Financial Ombudsman Service)**:
- Dispute resolution
- Customer complaints
- Final decisions binding on firms

**FSCS (Financial Services Compensation Scheme)**:
- Deposit protection (£85,000)
- Investment protection (£85,000)
- Insurance claims

## UK-Specific Terminology

Use consistent UK terminology in Skills:

**Tax wrappers**:
- ISA (Individual Savings Account): Cash ISA, Stocks & Shares ISA, Lifetime ISA, Junior ISA
- SIPP (Self-Invested Personal Pension)
- Personal pension
- Workplace pension

**Pensions**:
- State Pension (new state pension, old basic state pension + SERPS/S2P)
- Defined Benefit (DB) / Final Salary pension
- Defined Contribution (DC) / Money Purchase pension
- Auto-enrolment workplace pension
- Annual Allowance (£60,000 for 2024/25)
- Lifetime Allowance (abolished April 2024, replaced with Lump Sum Allowance/Death Benefit Allowance)

**Tax terms**:
- Income Tax: Personal Allowance, Basic Rate, Higher Rate, Additional Rate
- National Insurance: Class 1, 2, 3, 4
- Capital Gains Tax: Annual Exempt Amount
- Inheritance Tax: Nil-rate band, Residence nil-rate band
- Dividend Allowance
- Personal Savings Allowance

**Investment terms**:
- OEIC (Open-Ended Investment Company)
- Unit Trust
- Investment Trust
- VCT (Venture Capital Trust)
- EIS (Enterprise Investment Scheme)
- SEIS (Seed Enterprise Investment Scheme)

**Regulatory terms**:
- Retail Distribution Review (RDR)
- Treating Customers Fairly (TCF)
- Consumer Duty
- Client Money (CASS rules)
- Appropriate vs Suitable (execution-only vs advised)

## UK Annual Limits Pattern (2024/25)

Create centralized limits files that are updated annually (UK tax year: April 6 - April 5).

**Example: current-limits-2024-25.md**

```markdown
# 2024/25 UK Financial Planning Limits

**Last updated**: March 2024 (Budget Day)
**Tax year**: 6 April 2024 - 5 April 2025

## Income Tax (2024/25)

### Tax Rates and Bands (England, Wales, Northern Ireland)

**Personal Allowance**: £12,570
- Reduced by £1 for every £2 of income over £100,000
- Eliminated entirely at £125,140

| Band | Taxable Income | Rate |
|------|----------------|------|
| Basic rate | £0 - £37,700 | 20% |
| Higher rate | £37,701 - £125,140 | 40% |
| Additional rate | Over £125,140 | 45% |

**Scotland**: Has different income tax bands (Starter, Basic, Intermediate, Higher, Top)

### Dividend Allowance
**£500** (all taxpayers) - first £500 of dividends tax-free

**Dividend Tax Rates**:
- Basic rate: 8.75%
- Higher rate: 33.75%
- Additional rate: 39.35%

### Personal Savings Allowance
- Basic rate taxpayers: **£1,000**
- Higher rate taxpayers: **£500**
- Additional rate taxpayers: **£0**

## National Insurance (2024/25)

### Class 1 (Employees)
- Primary threshold: £12,570/year (£1,048/month)
- Rate: 10% on earnings £12,570 - £50,270
- Rate: 2% on earnings over £50,270

### Class 4 (Self-employed)
- Lower profits limit: £12,570
- Rate: 6% on profits £12,570 - £50,270
- Rate: 2% on profits over £50,270

### Class 2 (Self-employed flat rate)
- **Abolished** from April 2024

## Pension Limits (2024/25)

### Annual Allowance
**£60,000** - maximum annual pension contribution receiving tax relief

**Money Purchase Annual Allowance (MPAA)**: £10,000
- Applies after accessing pension flexibly (drawdown, UFPLS)

**Tapered Annual Allowance**:
- Starts: Threshold income >£200,000 AND Adjusted income >£260,000
- Reduces by £1 for every £2 over £260,000
- Minimum: £10,000 (fully tapered at £360,000 adjusted income)

### Lump Sum Allowance (from April 2024)
**£268,275** - maximum tax-free lump sum over lifetime
- Replaces Lifetime Allowance (abolished)

### Lump Sum and Death Benefit Allowance
**£1,073,100** - total of all lump sums and death benefits

### State Pension (2024/25)
**Full new State Pension**: £221.20/week (£11,502.40/year)
- Requires 35 qualifying years
- Minimum 10 years for any state pension

## ISA Limits (2024/25)

**Overall ISA limit**: **£20,000**
- Can be split across Cash ISA and Stocks & Shares ISA
- Or all in one type

**Lifetime ISA**:
- £4,000 annual limit (within overall £20,000)
- 25% government bonus
- For ages 18-39 (contributions)
- For first home or retirement (age 60+)

**Junior ISA**: **£9,000**

## Capital Gains Tax (2024/25)

**Annual Exempt Amount**: **£3,000** (reduced from £6,000 in 2023/24)

**CGT Rates** (non-property):
- Basic rate taxpayers: **10%**
- Higher/Additional rate: **20%**

**CGT Rates** (residential property):
- Basic rate: **18%**
- Higher/Additional rate: **24%**

**Business Asset Disposal Relief** (was Entrepreneurs' Relief):
- Lifetime limit: £1 million
- CGT rate: 10% on qualifying disposals

## Inheritance Tax (2024/25)

**Nil-Rate Band**: **£325,000**
- Frozen until April 2028

**Residence Nil-Rate Band**: **£175,000**
- For main residence passing to direct descendants
- Tapered away if estate >£2 million (£1 for every £2 over)

**Total potential exemption**: £500,000 (single), £1,000,000 (married couple)

**IHT Rate**: **40%** on amount over nil-rate bands

## Pensions Auto-Enrolment (2024/25)

**Minimum contributions**: 8% of qualifying earnings
- Employer: 3% minimum
- Employee: 5% (including tax relief)

**Qualifying earnings band**:
- Lower threshold: £6,240
- Upper threshold: £50,270

## Protected Tax Allowances

**Marriage Allowance**: £1,260
- Transfer 10% of Personal Allowance to spouse/civil partner
- Only if receiver is basic rate taxpayer

**Blind Person's Allowance**: £3,070

---

**Update annually**: March (Budget Day) and sometimes Autumn Statement
**Next update**: March 2025 (Budget)
```

## Suitability Report Examples

### UK FCA Suitability Report Example

```markdown
SUITABILITY REPORT
Advised by: Sarah Thompson, Diploma in Financial Planning
Firm: ABC Wealth Management Ltd (FCA Reference: 123456)
Client: James Wilson
Date: 1 March 2025

PERSONAL DETAILS:
Name: James Wilson
Date of Birth: 15 June 1975 (Age 49)
Marital Status: Married
Dependents: 2 children (ages 14, 16)
Occupation: IT Consultant (Self-employed)
Residence: Manchester

FINANCIAL SITUATION:

Income:
- Self-employment: £95,000/year (gross)
- Spouse employment: £45,000/year
- Combined household: £140,000/year gross

Assets:
- Cash savings: £60,000 (in Cash ISAs and savings accounts)
- Stocks & Shares ISAs: £45,000 (both spouses)
- Personal pension (SIPP): £180,000
- Spouse workplace pension: £85,000
- Property: £425,000 (home, owned jointly)

Liabilities:
- Mortgage: £195,000 (12 years remaining, £1,650/month)
- No other debts

Monthly Expenditure: £5,500 (including mortgage)
Emergency fund: £30,000 (5-6 months expenses) - adequate

OBJECTIVES:

Primary Objective:
You wish to invest £50,000 for long-term capital growth to supplement your retirement income. You plan to retire at age 65 (16 years from now). You do not require income from this investment before retirement and have separate emergency funds.

Secondary Objectives:
- Build retirement fund alongside existing pensions
- Maximise tax efficiency
- Maintain flexibility for future needs

ATTITUDE TO RISK:

Risk Profile Assessment:
Based on our risk profiling questionnaire (FE Analytics) and detailed discussion, your attitude to risk is assessed as **Medium** (5 out of 7).

You indicated:
- Understanding that investments can fall in value
- Willingness to accept portfolio volatility for potential growth
- Comfortable with potential portfolio decline of 15-20% in adverse markets
- Would not panic-sell during market downturns
- Previous experience with Stock & Shares ISAs gives you realistic expectations

Risk Capacity:
You have strong capacity for loss:
- Stable self-employment income (£95,000/year for past 5 years)
- Emergency fund in place (£30,000)
- No high-interest debts
- This £50,000 represents 20% of your liquid assets (£250,000 total)
- Would not affect standard of living if portfolio declined

16-year time horizon to retirement provides sufficient time to recover from market downturns.

KNOWLEDGE AND EXPERIENCE:

Education: BSc Computer Science
Investment Experience:
- Held Stocks & Shares ISAs for 8 years
- Understand basic investment concepts (equities, bonds, funds, diversification)
- Familiar with ISA rules and tax treatment
- Active management of SIPP (via platform, select funds yourself)

Assessment: Informed investor with practical experience. Suitable for mainstream investment products. You understand investment risk and have realistic expectations about volatility and returns.

RECOMMENDATION:

I recommend you invest £50,000 in a **Diversified Multi-Asset Portfolio** using your ISA allowances over 2-3 tax years:

**Year 1 (2024/25)**: £20,000 to Stocks & Shares ISA
**Year 2 (2025/26)**: £20,000 to Stocks & Shares ISA
**Year 3 (2026/27)**: £10,000 to Stocks & Shares ISA

**Proposed Portfolio Allocation** (60% equities, 35% bonds, 5% alternatives):

Equity Funds (60% = £30,000):
- UK Equity Index Fund: 20% (£10,000)
- Global Developed Markets Equity: 30% (£15,000)
- Emerging Markets Equity: 10% (£5,000)

Bond Funds (35% = £17,500):
- UK Government Bonds (Gilts): 15% (£7,500)
- Global Investment Grade Corporate Bonds: 20% (£10,000)

Alternative Assets (5% = £2,500):
- Property Fund (UK Commercial Property): 5% (£2,500)

WHY THIS IS SUITABLE:

Investment Objectives:
The portfolio targets long-term capital growth over 16 years to retirement. The 60/40 equity/bond allocation historically achieves 6-7% annual returns (gross, before fees) over long periods, appropriate for supplementing retirement income. This provides balance between growth potential (equities) and stability (bonds).

Risk Profile Match:
60% equity allocation aligns with your Medium risk profile (5/7). Historical analysis shows 60/40 portfolios experience maximum drawdowns of 18-22% in severe bear markets (e.g., 2008), within your stated tolerance (15-20%). More conservative than pure equity (which could fall 30-40%) but more growth-oriented than low-risk portfolios (20-30% equity).

Time Horizon:
16 years to retirement is appropriate for 60% equity allocation. Sufficient time to:
- Ride out market volatility
- Benefit from long-term equity growth
- Recover from potential bear markets

We will review and potentially de-risk portfolio as you approach retirement (typically starting 5-10 years before).

Financial Situation:
You can comfortably afford £50,000 investment:
- High income (£140,000 household)
- Existing emergency fund (£30,000)
- Low debt (only mortgage)
- This represents 20% of liquid assets, maintaining diversification

Monthly surplus after expenses is £6,000+, so you can continue to contribute to pensions and savings alongside this investment.

Knowledge and Experience:
Your investment experience (8 years Stocks & Shares ISAs, active SIPP management) and professional background demonstrate capability to understand this portfolio. You're familiar with ISA rules, fund investing, and market volatility from personal experience.

TAX WRAPPER - ISA:

Why ISA:
- Tax-free growth (no CGT on gains)
- Tax-free withdrawals in retirement
- No tax on dividends within ISA
- Flexibility (can access anytime if needed, unlike pension)
- £20,000 annual allowance each tax year
- Complements existing pensions (diversification of tax treatment)

Phased Investment (£20k + £20k + £10k):
- Maximises ISA allowances across 3 tax years
- Spreads investment timing (mild pound-cost averaging effect)
- Maintains cash flow flexibility
- Can adjust allocations in years 2-3 if circumstances change

Considered: Pension vs ISA
- Pension: Higher tax relief (40% for higher-rate taxpayer), but locked until 55 (rising to 57 in 2028)
- ISA: No upfront tax relief, but total flexibility and tax-free growth
- Recommendation: ISA suitable given you're already maximising pension contributions (£40,000/year into SIPP) and value flexibility

FUND SELECTION RATIONALE:

UK Equity Index (20%):
- Low-cost index tracker (0.06% OCF)
- Exposure to domestic market (FTSE All-Share)
- Provides some home bias (comfortable with UK companies)

Global Developed Markets (30%):
- Geographic diversification (US, Europe, Japan, etc.)
- Largest allocation (core of equity holdings)
- Low-cost index fund (0.12% OCF)

Emerging Markets (10%):
- Higher growth potential (China, India, Brazil, etc.)
- Smaller allocation due to higher volatility
- Diversifies away from developed markets
- OCF 0.25%

UK Government Bonds (15%):
- Defensive asset (stability during equity downturns)
- Medium duration (5-10 year gilts)
- Low correlation with equities
- OCF 0.10%

Global Investment Grade Corporate Bonds (20%):
- Income generation (higher yields than gilts)
- Diversification across geographies and issuers
- Investment-grade only (lower default risk)
- OCF 0.18%

Property Fund (5%):
- Commercial property (offices, retail, industrial)
- Diversification (different risk/return profile from equities/bonds)
- Potential inflation hedge
- Small allocation due to liquidity considerations
- OCF 0.75%

All funds selected based on:
- Low costs (passive index funds where suitable)
- Broad diversification
- Strong track record and fund size
- Availability on platform

PLATFORM SELECTION:

Recommended Platform: XYZ Investment Platform

Why XYZ Platform:
- Platform fee: 0.25% annually (capped at £200/year for £50k portfolio)
- Wide fund selection (all recommended funds available)
- Online access and mobile app
- Robust security and FCA regulation
- Strong customer service
- ISA administration included
- Regular statements and valuation reports

**Total Costs (Annual)**:
- Platform fee: 0.25% (£125 on £50,000, capped at £200)
- Weighted average fund OCF: 0.17% (£85 on £50,000)
- Total: 0.42% annually (£210 on £50,000 in year 1)

No dealing charges for monthly contributions or rebalancing (up to 2 trades/month free).

ALTERNATIVES CONSIDERED:

Alternative 1: Discretionary Fund Management (DFM)
- Pros: Professional active management, tailored portfolios
- Cons: Higher fees (1.0-1.5% + fund costs = 1.5-2.0% total), often no better returns than index-based approach after fees
- Why rejected: Costs reduce returns significantly over 16 years. £50k at 6% returns costs £18k more over 16 years vs recommended 0.42% cost approach

Alternative 2: Direct Equity Investment (Individual Shares)
- Pros: No fund management fees, full control
- Cons: Requires significant time, expertise, research; concentration risk; trading costs
- Why rejected: You indicated preference for diversified funds over individual share selection; time constraints given work commitments

Alternative 3: Ready-made Portfolio/Robo-Adviser
- Pros: Simple, automated rebalancing, very low cost
- Cons: Less tailored, rigid allocations, limited customisation
- Why rejected: Your experience level and desire for some involvement in fund selection suited bespoke portfolio. However, this is viable alternative if you prefer simplicity.

Alternative 4: Cash Savings
- Pros: Capital secure, instant access
- Cons: Returns below inflation (current rates 4-5%, inflation 4%), purchasing power declines over time
- Why rejected: 16-year horizon suited to growth assets. Cash appropriate for emergency fund (already have £30,000) but insufficient for long-term growth

Alternative 5: More Aggressive Allocation (80-100% equities)
- Pros: Higher expected long-term returns
- Cons: Higher volatility (potential 25-40% drawdowns), exceeds risk tolerance
- Why rejected: Would not align with Medium risk profile; you indicated 15-20% decline is maximum comfortable level

RISKS:

Market Risk:
- Portfolio value will fluctuate with market conditions
- Equities (60% of portfolio) can be volatile
- Historical worst-case: 60/40 portfolio declined ~22% in 2008 financial crisis
- No guarantee of positive returns
- Past performance not indicative of future results

Interest Rate Risk:
- Bond values fall when interest rates rise
- Affects bond portion (35% of portfolio)
- Mitigated by diversification across gilts and corporate bonds, medium duration

Inflation Risk:
- If returns don't exceed inflation, purchasing power declines
- Cash and bonds particularly vulnerable
- Equities historically provide inflation protection long-term

Currency Risk:
- International holdings (Global Equities, Global Bonds) exposed to currency fluctuations
- Pound strength/weakness affects returns
- Some funds hedge currency risk, others don't
- Diversification across currencies provides some natural hedge

Property Fund Specific Risk:
- Property funds can suspend trading during market stress (liquidity risk)
- Happened in 2016 (Brexit) and 2020 (COVID)
- Small allocation (5%) limits impact
- Be prepared to wait for access if suspension occurs

Concentration Risk:
- 20% in UK equity/property (30% total UK exposure) creates home bias
- UK economic downturn would impact significantly
- Mitigated by 70% international diversification

REBALANCING:

Portfolio will drift from target allocation due to different asset class performance.

Rebalancing Strategy:
- Review quarterly
- Rebalance if any allocation drifts >5% from target
- Typically annually unless significant drift
- Use new contributions to rebalance (avoid selling when possible)
- Selling to rebalance is tax-free within ISA (benefit of ISA wrapper)

Example:
- Target: 60% equities, 35% bonds, 5% property
- After strong equity year: 67% equities, 31% bonds, 2% property
- Action: Rebalance by directing new contributions to bonds/property, or selling equities and buying bonds

ONGOING ADVICE AND MONITORING:

Annual Review:
We will meet annually (or more frequently if you prefer) to:
- Review portfolio performance
- Check allocations and rebalance if needed
- Update financial circumstances
- Reassess risk profile
- Adjust strategy as you approach retirement
- Discuss any additional contributions

Ad-hoc Reviews:
Contact me for review if:
- Material change in circumstances (income, expenses, family)
- Change in objectives or time horizon
- Significant market event causing concern
- You wish to withdraw funds
- Any questions about investments or performance

De-risking Approach Retirement:
Starting 5-10 years before retirement, we will discuss gradually reducing equity allocation and increasing bonds/cash to reduce volatility as you approach income drawdown phase.

My Responsibilities:
- Monitor fund performance vs benchmarks
- Alert you to any fund changes or issues
- Recommend rebalancing when needed
- Provide annual portfolio valuation and performance report
- Ongoing suitability reviews

Ongoing Advice Fee: 0.5% annually (£250 on £50k, reviewed annually)
- Includes annual review meeting
- Ongoing monitoring and recommendations
- Ad-hoc advice and support
- Separate from platform/fund costs

CONSUMER DUTY:

Under FCA Consumer Duty (effective July 2023), I must ensure:
- This advice delivers good outcomes for you
- The products and services are fit for purpose
- The price is fair value for the service provided
- Communications are clear and support good decisions
- Customer support is effective

I confirm this recommendation meets Consumer Duty standards and is in your best interests.

CANCELLATION RIGHTS:

You have 14 days from account opening to cancel without penalty.

COMPLAINTS:

If you're unhappy with this advice or service:
1. Contact us: complaints@abcwealth.co.uk
2. We will investigate and respond within 8 weeks
3. If unresolved, you can refer to Financial Ombudsman Service (free)

FINANCIAL SERVICES COMPENSATION SCHEME (FSCS):

XYZ Platform and funds are FSCS protected:
- Investment protection: Up to £85,000 per person, per firm
- If platform or fund provider fails, FSCS may compensate

NEXT STEPS:

If you wish to proceed:
1. Sign this suitability report (confirms you've received and understood)
2. Complete XYZ Platform ISA application (I can assist)
3. Transfer £20,000 for 2024/25 ISA subscription
4. I will implement recommended portfolio
5. You'll receive confirmation and valuation within 2 weeks
6. Schedule annual review (March 2026)

Additional 2025/26 subscription (£20k): We'll discuss timing in early 2025/26 tax year
Final subscription 2026/27 (£10k): We'll discuss in early 2026/27 tax year

IMPORTANT:

You should only proceed if you:
- Understand the recommended investments and their risks
- Are comfortable with potential losses (up to 20% in severe markets)
- Agree this aligns with your objectives and risk tolerance
- Understand all fees and charges
- Have no remaining questions

Do you have any questions before proceeding?

Client Signature: _________________ Date: _______
Adviser Signature: _________________ Date: _______

---

**FCA Regulatory Statement:**
ABC Wealth Management Ltd is authorised and regulated by the Financial Conduct Authority (FCA Reference: 123456). Registered office: [address]. Registered in England & Wales No. [number].

This suitability report is based on your circumstances as described. If any details are incorrect or your circumstances change, please inform us immediately as this may affect the suitability of our recommendation.

Advice fees are subject to VAT where applicable.
```

## UK Compliance Workflows

### SM&CR Responsibilities Workflow

```markdown
## Senior Managers & Certification Regime (SM&CR) - Responsibilities Mapping

**Applies to**: All FCA-regulated firms (Enhanced regime for banks/insurers, Core regime for other firms)

Copy this workflow:

```
SM&CR Implementation Checklist:
- [ ] Step 1: Identify Senior Management Functions (SMFs)
- [ ] Step 2: Create Statements of Responsibilities
- [ ] Step 3: Map Responsibilities
- [ ] Step 4: Responsibilities Map
- [ ] Step 5: Certify Certification Staff
- [ ] Step 6: Conduct Reference Checks
- [ ] Step 7: Annual Review and Updates
```

**Step 1: Identify Senior Management Functions**

Determine which SMFs apply to your firm:

**Core Regime (most firms)**:
- SMF1: Chief Executive
- SMF3: Executive Director
- SMF16: Compliance Oversight
- SMF17: Money Laundering Reporting Officer (MLRO)
- SMF27: Partner (for partnerships)

**Enhanced Regime (banks, insurers, large investment firms)**:
Additional SMFs including SMF2 (CFO), SMF4 (CRO), SMF5 (Head of Internal Audit), etc.

**Step 2: Create Statements of Responsibilities**

For each SMF holder, create detailed Statement of Responsibilities:

**Required content**:
- All FCA Prescribed Responsibilities allocated to the individual
- Any other responsibilities allocated to the individual
- Responsibilities for implementing firm's policies and procedures
- Management and supervision of Certification Staff
- Reporting lines

**Example Statement** (SMF16 - Compliance Oversight):

```
STATEMENT OF RESPONSIBILITIES
Individual: Jane Smith
Function: SMF16 - Compliance Oversight
Firm: ABC Wealth Ltd

PRESCRIBED RESPONSIBILITIES:
1. Compliance with FCA Principles and rules
2. Reporting to FCA (regulatory returns, notifications)
3. Implementation of firm's policies and procedures relating to compliance

ALLOCATED RESPONSIBILITIES:
4. Oversight of advice quality through file reviews
5. Management of complaints handling process
6. Training and competence scheme administration
7. Client Money and Assets (CASS) compliance
8. Financial promotions approval
9. Liaison with external compliance consultant
10. Conduct Rules training for all staff

MANAGEMENT RESPONSIBILITIES:
- Line management of Compliance Administrator
- Supervision of 15 advisers (Certified persons)
- Member of Executive Committee

REPORTING:
- Reports to: CEO (SMF1)
- Reports received from: Compliance Administrator, External Compliance Consultant
- Escalation route: Board of Directors

LAST UPDATED: [Date]
```

**Step 3: Map Responsibilities**

Create comprehensive map showing:
- All activities and functions of the firm
- Which SMF is responsible for each
- No gaps or unclear ownership

**Use Responsibilities Map template** (FCA provides guidance)

**Step 4: Responsibilities Map**

Submit Responsibilities Map to FCA:
- Via Connect system
- Within 3 months of any material changes
- Annually review even if no changes

**Step 5: Certify Certification Staff**

Identify staff requiring certification (not SMFs, not ancillary staff):

**Certification Functions**:
- Client-dealing staff (advisers, investment managers)
- Proprietary traders
- Significant management (not SMF level)
- Material risk-takers
- Algorithmic trading staff

**Certification process**:
1. Assess competence (qualifications, experience, training)
2. Assess honesty, integrity, reputation (regulatory record, references)
3. Check financial soundness (bankruptcy, CCJs)
4. Assess Conduct Rules compliance
5. Issue Certificate (valid 12 months)

**Annual re-certification required**

**Step 6: Conduct Reference Checks**

When hiring SMFs or Certified staff:

**Regulatory References**:
- Request from previous 6 years employers (FCA-regulated firms)
- Must cover: disciplinary actions, Conduct Rules breaches, competence concerns
- Previous employer must provide within 6 weeks
- Keep for 6 years

**Update references** when individual leaves (provide to new employer)

**Step 7: Annual Review and Updates**

**Annually review**:
- Statements of Responsibilities (still accurate?)
- Responsibilities Map (any gaps or changes?)
- Certifications (re-certify all Certification Staff)
- Conduct Rules training (all staff)
- Fitness and propriety assessments

**Update FCA** when material changes to SMF responsibilities or Responsibilities Map

**Maintain records**:
- Training records: 6 years
- Certificates: 6 years after individual leaves
- Regulatory references: 6 years
- Breach notifications: Indefinitely
```

## UK Calculation Scripts

**⚠️ CRITICAL PRINCIPLE: NEVER trust LLM for financial calculations**

See [Calculation Scripts Principle](../CALCULATION_SCRIPTS_PRINCIPLE.md) for complete explanation.

### Available Scripts

All UK financial calculation scripts are in **`scripts/`** directory. See [scripts/README.md](scripts/README.md) for complete documentation.

**Pension calculations** (COMING SOON):
- `pension_needs.py` - Comprehensive pension needs analysis
- `annual_allowance_calculator.py` - Annual Allowance with taper
- `lump_sum_calculator.py` - Lump Sum Allowance calculations
- `drawdown_calculator.py` - Pension drawdown planning

**Tax calculations** (COMING SOON):
- `income_tax_calculator.py` - Income tax (England/Wales, Scotland, NI)
- `capital_gains_calculator.py` - CGT with annual exempt amount
- `inheritance_tax_calculator.py` - IHT with nil-rate bands
- `ni_calculator.py` - National Insurance contributions

**Investment accounts** (COMING SOON):
- `isa_allowance_tracker.py` - ISA allowance tracking and limits

### Pattern for Using Scripts in Skills

**In SKILL.md, ALWAYS follow this pattern**:

```markdown
## Pension Needs Analysis

**IMPORTANT**: Do NOT calculate pension needs yourself. ALWAYS use the validated script.

**Run the calculation**:

```bash
python scripts/pension_needs.py \
  --current-income [amount] \
  --age [current_age] \
  --retirement-age [retirement_age] \
  --output pension_analysis.json
```

**Review the output**:

The script produces detailed analysis including:
- Required pension pot value
- Annual/monthly contributions needed
- State Pension estimate
- Annual Allowance usage
- Verification results

Only proceed if `verification.verification_passed` is `true`.

**Explain to client**:

Use values from JSON output to explain the retirement plan and required savings.

**DO NOT**:
- ❌ Generate your own calculation code
- ❌ Calculate values directly
- ❌ Modify the script without testing
```

### UK-Specific Calculation Considerations

**Tax Year**: April 6 - April 5 (not calendar year)
- All tax, pension, and ISA limits follow tax year
- Scripts must use tax year parameter, not calendar year
- Current: 2024/25 tax year (6 April 2024 - 5 April 2025)

**Regional Variations in Income Tax**:
- England/Wales: Standard bands
- Scotland: 6 tax bands (starter, basic, intermediate, higher, advanced, top)
- Northern Ireland: Same as England/Wales
- Scripts must support `--region` parameter

**State Pension Complexity**:
- New State Pension (post-April 2016): £221.20/week
- Old State Pension (pre-April 2016): More complex calculation
- Scripts should use simplified estimation unless full NI record available

**Consumer Duty Compliance**:
- FCA Consumer Duty requires clear, accurate calculations
- Scripts must produce output that supports good customer outcomes
- Verbose output helps explain calculations to clients

## Resources

### UK Regulatory Sources

- **FCA**: [www.fca.org.uk](https://www.fca.org.uk)
  - FCA Handbook: [handbook.fca.org.uk](https://www.handbook.fca.org.uk)
  - COBS (Conduct of Business): Product governance, suitability, appropriateness
  - Consumer Duty: [FCA Consumer Duty](https://www.fca.org.uk/firms/consumer-duty)
  - Connect System: [connect.fca.org.uk](https://connect.fca.org.uk)

- **HMRC**: [www.gov.uk/hmrc](https://www.gov.uk/government/organisations/hm-revenue-customs)
  - Tax rates and allowances: [www.gov.uk/income-tax-rates](https://www.gov.uk/income-tax-rates)
  - Pension schemes: [www.gov.uk/tax-on-your-private-pension](https://www.gov.uk/tax-on-your-private-pension)

- **TPR**: [www.thepensionsregulator.gov.uk](https://www.thepensionsregulator.gov.uk)
  - Auto-enrolment: [www.thepensionsregulator.gov.uk/employers](https://www.thepensionsregulator.gov.uk/en/business-advisers/automatic-enrolment)

- **FOS**: [www.financial-ombudsman.org.uk](https://www.financial-ombudsman.org.uk)
  - Ombudsman decisions: [www.financial-ombudsman.org.uk/decisions-case-studies](https://www.financial-ombudsman.org.uk/decisions-case-studies)

- **FSCS**: [www.fscs.org.uk](https://www.fscs.org.uk)
  - Protection limits: [www.fscs.org.uk/what-we-cover](https://www.fscs.org.uk/what-we-cover)

- **PFS (Personal Finance Society)**: [www.thepfs.org](https://www.thepfs.org)
  - Professional standards and qualifications

---

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)
