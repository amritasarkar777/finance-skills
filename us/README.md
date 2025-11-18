# US Financial Services Skills

Professional Claude skills for SEC, FINRA, and state-regulated financial services in the United States.

## 🇺🇸 US Skills Overview

**Regulatory Framework:** SEC, FINRA, State Securities Regulators
**Current for:** 2024/2025 tax year and regulations
**Updated:** November 2024

### Available Skills (5)

#### Investment Advisory

**[investment-adviser](./investment-adviser/)**
Registered Investment Adviser (RIA) and Investment Adviser Representative (IAR) with SEC and state regulatory expertise. Provides fiduciary investment advice, portfolio management, and financial planning.

**Use for:**
- Asset allocation and portfolio construction
- Investment advice as a fiduciary
- Form ADV Parts 1, 2A, 2B preparation and updates
- Fiduciary duty compliance (duty of care and loyalty)
- Fee structures and inducement disclosures
- SEC/state regulatory compliance
- Client categorization and suitability assessments
- Best execution obligations

**Includes:** 2 files (SKILL.md + fiduciary-duty-guide.md)

**Key Regulations:**
- Investment Advisers Act of 1940
- Form ADV and Form CRS requirements
- Fiduciary standard
- Marketing Rule (2021)
- Custody Rule

---

#### Retirement Planning

**[retirement-specialist](./retirement-specialist/)**
Retirement planning specialist with expertise in 401(k), 403(b), IRAs, Roth conversions, Social Security optimization, and Required Minimum Distributions.

**Use for:**
- 401(k)/403(b)/457 plan strategies and contribution limits
- Traditional IRA and Roth IRA planning
- Roth conversion strategies (backdoor Roth, mega backdoor Roth)
- Social Security claiming optimization
- Required Minimum Distribution (RMD) calculations and planning
- Withdrawal strategies (4% rule, dynamic withdrawals, tax-efficient sequencing)
- Pension decisions (lump sum vs annuity)
- Medicare planning and IRMAA management
- SECURE Act 1.0 and 2.0 provisions

**Includes:** 1 file (comprehensive SKILL.md covering all retirement planning topics)

**Key Topics:**
- **2024 Contribution Limits**: 401(k) $23,000 (+$7,500 catch-up), IRA $7,000 (+$1,000 catch-up)
- **2025 Contribution Limits**: 401(k) $23,500 (+$7,500 catch-up), enhanced 60-63 catch-up
- **RMD Ages**: 73 (born 1951-1959), 75 (born 1960+)
- **Social Security**: FRA 67, delayed credits 8%/year to age 70
- **SECURE Act 2.0**: RMD age increases, enhanced catch-ups, QCD limit increases

---

#### Comprehensive Financial Planning

**[financial-planner](./financial-planner/)**
CERTIFIED FINANCIAL PLANNER® professional providing comprehensive financial planning across all CFP Board practice domains. Integrates retirement, investment, tax, estate, insurance, and education planning following CFP Board Code of Ethics and Standards of Conduct.

**Use for:**
- 7-step CFP Board financial planning process
- Holistic financial plans integrating all life areas
- Cash flow analysis and budgeting
- Net worth statements and balance sheet management
- Retirement planning projections
- Investment policy statements and asset allocation
- Tax planning strategies (tax-loss harvesting, Roth conversions, charitable giving)
- Estate planning coordination (wills, trusts, beneficiary designations)
- Education funding (529 plans, Coverdell ESAs, UGMA/UTMA)
- Insurance needs analysis (life, disability, LTC, umbrella)
- CFP Board Practice Standards compliance

**Includes:** 1 comprehensive file covering all 8 CFP principal knowledge topics

**Key Standards:**
- CFP Board Code of Ethics and Standards of Conduct (2020)
- Fiduciary duty at all times (not just when planning)
- Practice Standards for the Financial Planning Process
- Duty of Care, Loyalty, Follow Client Instructions
- 7-step process: Understanding, Data Gathering, Analysis, Recommendations, Presentation, Implementation, Monitoring

---

#### Compliance Officer (SEC/FINRA)

**[compliance-officer](./compliance-officer/)**
SEC and FINRA Compliance Officer for investment advisers and broker-dealers. Implements compliance programs, conducts examinations, manages regulatory filings, supervises registered persons, and prepares for SEC/FINRA examinations.

**Use for:**
- Designing and implementing RIA/BD compliance programs
- Chief Compliance Officer (CCO) responsibilities
- Annual compliance reviews and testing
- Form ADV compliance and accuracy reviews
- Marketing Rule 2021 implementation (testimonials, endorsements, performance)
- AML/BSA programs (SAR filing, CIP, OFAC screening)
- FINRA supervision framework (Rules 3110, 3120, 3130)
- Customer complaint handling and Rule 4530 reporting
- SEC and FINRA examination preparation
- Code of Ethics implementation and personal trading monitoring

**Includes:** 1 comprehensive file covering compliance program design, exam preparation, and regulatory requirements

**Key Regulations:**
- Investment Advisers Act Rule 206(4)-7 (Compliance Program)
- Form ADV Parts 1A, 2A, 2B, and Form CRS
- Marketing Rule 206(4)-1 (2021)
- FINRA Rules 3110 (Supervision), 3120 (Supervisory Control), 4530 (Reporting)
- Bank Secrecy Act (BSA) and Anti-Money Laundering (AML)
- FINRA Rule 2210 (Communications)

---

#### Insurance Specialist

**[insurance-specialist](./insurance-specialist/)**
US Insurance Specialist for life, disability, long-term care, and annuity planning. Conducts needs analysis, compares policy types, explains underwriting classes, recommends benefit amounts and riders, and structures annuities for retirement income.

**Use for:**
- Life insurance needs analysis (human life value vs needs-based approach)
- Policy type comparisons (term, whole life, universal, variable life)
- Underwriting class explanations (preferred plus, standard, table ratings)
- Disability income protection (own occupation vs any occupation definitions)
- Long-term care planning (traditional LTC, hybrid life/LTC policies)
- Annuity strategies (immediate, deferred, fixed, variable, indexed)
- Business insurance (key person, buy-sell agreements, group benefits)
- Rider recommendations (waiver of premium, accelerated death benefit, LTC riders)
- State insurance regulation compliance
- Licensing requirements (Life & Health, Variable Contracts)

**Includes:** 1 comprehensive file covering all major insurance product types and planning strategies

**Key Topics:**
- **Life Insurance**: Term, whole life, universal life (UL/IUL), variable life (VL/VUL)
- **Disability**: Own occ vs any occ, elimination periods, benefit periods, COLA riders
- **Long-Term Care**: Traditional LTC vs hybrid policies, inflation protection, partnership programs
- **Annuities**: Immediate vs deferred, fixed vs variable vs indexed, payout options, tax treatment
- **Business**: Key person insurance, cross-purchase vs entity purchase buy-sell agreements
- **2024 LTC Costs**: Nursing home $96k-$120k/year, assisted living $48k-$72k/year

---

## Installation

### For Project Use

```bash
# Clone the repository
git clone https://github.com/yourusername/financial-services-skills.git

# Copy US skills to your project
cp -r financial-services-skills/us/* /path/to/your/project/

# Or copy individual skills
cp -r financial-services-skills/us/investment-adviser /path/to/your/project/
cp -r financial-services-skills/us/retirement-specialist /path/to/your/project/
cp -r financial-services-skills/us/financial-planner /path/to/your/project/
cp -r financial-services-skills/us/compliance-officer /path/to/your/project/
cp -r financial-services-skills/us/insurance-specialist /path/to/your/project/
```

### For Personal Use

```bash
# macOS/Linux
mkdir -p ~/.claude/skills
cp -r financial-services-skills/us/investment-adviser ~/.claude/skills/

# Windows
mkdir %USERPROFILE%\.claude\skills
xcopy financial-services-skills\us\investment-adviser %USERPROFILE%\.claude\skills\investment-adviser\ /E /I
```

## US Regulatory Context

### Federal Regulation

**Securities and Exchange Commission (SEC):**
- Investment Advisers Act of 1940
- Investment Company Act of 1940
- Securities Act of 1933
- Securities Exchange Act of 1934
- Registration threshold: $110M+ AUM for federal registration

**FINRA (Financial Industry Regulatory Authority):**
- Self-regulatory organization for broker-dealers
- Series exams: 6, 7, 63, 65, 66, etc.
- Regulation Best Interest (Reg BI) for broker-dealers

**Department of Labor (DOL):**
- ERISA (Employee Retirement Income Security Act)
- Fiduciary rule for retirement accounts
- 401(k) and pension plan regulation

**Internal Revenue Service (IRS):**
- Tax-qualified retirement plans
- Required Minimum Distributions
- Tax code provisions (IRC)

### State Regulation

**State Securities Regulators:**
- Small advisers (<$110M AUM typically)
- Series 65 or Series 66 exams
- State-specific requirements (net worth, bonding)
- Coordinated through NASAA (North American Securities Administrators Association)

**State Insurance Departments:**
- Insurance products and annuities
- Variable annuities (dual-registered)
- Life insurance and long-term care

### Authorization Required

Users must:
- ✅ Hold appropriate licenses (Series 65/66 for state RIAs, Series 7/63 for BDs)
- ✅ Register with SEC (if $110M+ AUM) or state securities regulator
- ✅ Pass required examinations
- ✅ Maintain errors & omissions insurance
- ✅ Complete continuing education requirements
- ✅ Act as fiduciary (for RIAs) or meet Reg BI standard (for BDs)

## Current Regulatory Framework

### Investment Adviser Standards

**Fiduciary Duty (RIAs):**
- Duty of care: Provide suitable advice, conduct reasonable investigation
- Duty of loyalty: Avoid conflicts or fully disclose, act in client's best interest
- Ongoing obligation: Monitor accounts, update recommendations

**Form ADV:**
- Part 1: Registration information, updated annually within 90 days of fiscal year-end
- Part 2A: Brochure describing services, fees, conflicts (delivered to clients annually)
- Part 2B: Brochure supplement for individual advisers

**Form CRS (Client Relationship Summary):**
- Required since June 2020
- One-page summary of services, fees, conflicts, standard of conduct
- Compare RIA vs BD services

### Retirement Account Rules (2024/2025)

**Contribution Limits:**
- 401(k)/403(b)/457: $23,000 (2024), $23,500 (2025)
- Catch-up (50+): $7,500 (2024/2025)
- Enhanced catch-up (60-63): $10,000 (starting 2025)
- IRA: $7,000 (2024/2025), catch-up $1,000

**RMD Rules (SECURE Act 2.0):**
- Born 1951-1959: RMD starts age 73
- Born 1960+: RMD starts age 75
- Reduced penalty: 25% (down from 50%), 10% if corrected within 2 years
- QCD limit: $105,000 (2024, indexed)

**Social Security:**
- Full Retirement Age: 67 (born 1960+)
- Early claiming: Age 62 (~30% reduction)
- Delayed credits: 8%/year from FRA to age 70
- Maximum benefit (2024): ~$3,822/month at FRA, ~$4,873/month at 70

## Key US Resources

**Regulatory:**
- SEC: https://www.sec.gov
- FINRA: https://www.finra.org
- IRS Retirement Plans: https://www.irs.gov/retirement-plans
- Social Security Administration: https://www.ssa.gov
- DOL (ERISA): https://www.dol.gov/agencies/ebsa

**Professional Organizations:**
- CFP Board (Certified Financial Planner): https://www.cfp.net
- CFA Institute (Chartered Financial Analyst): https://www.cfainstitute.org
- FPA (Financial Planning Association): https://www.onefpa.org
- NAPFA (National Association of Personal Financial Advisors): https://www.napfa.org

**Continuing Education:**
- CFP CE requirements: 30 hours every 2 years
- State RIA requirements: Varies by state
- FINRA CE: Regulatory Element + Firm Element

## Planned Skills (Coming Soon)

**Investment & Advisory:**
- Wealth Manager - High-net-worth client strategies, estate planning, philanthropy
- Portfolio Manager - Active management, security selection, tactical allocation

**Broker-Dealer:**
- Registered Representative - Series 7 licensed, Reg BI compliance
- Securities Analyst - Investment research, equity/fixed income analysis

**Retirement & Benefits:**
- 401(k) Plan Administrator - Plan design, compliance, fiduciary responsibilities
- Pension Consultant - Defined benefit plans, actuarial services

**Tax & Estate:**
- Tax Advisor - Federal/state tax planning, year-end strategies
- Estate Planner - Wills, trusts, estate tax planning, wealth transfer

## Contributing to US Skills

We welcome contributions! To contribute:

1. Ensure compliance with current SEC/FINRA/IRS regulations
2. Include appropriate licenses and qualifications required
3. Reference official regulatory sources and guidance
4. Provide practical examples and scenarios
5. Include proper disclaimers and compliance notices
6. Update for annual changes (tax limits, contribution limits, etc.)

## Maintenance Schedule

**Annual Updates (January):**
- IRS contribution limits and phase-outs
- Social Security COLA adjustments
- Medicare Part B/D premiums and IRMAA thresholds
- Federal tax brackets and standard deductions

**Regulatory Updates (Ongoing):**
- SEC rule changes and guidance
- FINRA rule amendments
- DOL fiduciary provisions
- State law changes

**Professional Standards (Periodic):**
- CFP Board Practice Standards
- CFA Institute Code of Ethics
- NAPFA Fiduciary Oath

---

**Disclaimer:** These skills provide guidance based on US federal and state regulations as of November 2024. Always verify current rules, obtain appropriate licenses, and apply professional judgment. Not a substitute for SEC/state registration, required examinations, or professional advice.

---

[← Back to main repository](../README.md)
