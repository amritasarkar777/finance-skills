# UK Financial Services Skills

Professional Claude skills for FCA-regulated financial services in the United Kingdom. These skills provide deep domain expertise across financial advice, compliance, pensions, protection, and mortgages.

## 🇬🇧 UK Skills Overview

**Regulatory Framework:** Financial Conduct Authority (FCA)
**Current for:** 2024/25 tax year
**Updated:** November 2024

### Available Skills (6)

#### Financial Planning & Advice

**[financial-adviser](./financial-adviser/)**
Experienced UK Financial Adviser with holistic financial planning expertise. Provides investment, pension, and protection advice following COBS rules and Consumer Duty.

**Use for:**
- Client suitability assessments and fact-finding
- Retirement and pension consolidation planning
- ISA and investment recommendations
- Protection needs analysis
- Tax planning (2024/25 allowances)
- Working with CRM tools (Xplan, Intelliflo, FE Analytics, Cashcalc)

**Includes:** 7 files (SKILL.md + 6 reference files covering regulatory framework, tax rules, pension knowledge, CRM tools, fact-finding, and suitability)

---

#### Technical & Research

**[paraplanner](./paraplanner/)**
Technical paraplanning specialist for report writing and research. Expert in suitability report preparation, pension transfer documentation, investment comparisons, and compliance checking.

**Use for:**
- Structuring suitability reports
- Technical research and analysis
- Pension transfer documentation
- Calculation verification
- Report quality review

**Includes:** 3 files (SKILL.md + 2 reference files: report writing guide, compliance checklist)

---

**[pension-specialist](./pension-specialist/)**
Deep pension technical expertise including DB transfers, annual allowance calculations, drawdown planning, and complex pension structures.

**Use for:**
- DB pension transfer analysis (TVAS, critical yield)
- Annual allowance calculations with carry forward and tapering
- MPAA triggers and money purchase annual allowance
- Drawdown sustainability modeling
- Death benefits planning (before/after 75)
- Pension consolidation assessments
- SSAS schemes for business owners
- State pension maximization strategies

**Includes:** 10 files (SKILL.md + 9 comprehensive reference files covering all pension technical areas)

---

#### Compliance & Oversight

**[compliance-officer](./compliance-officer/)**
FCA compliance expert for regulatory oversight and file reviews. Provides interpretation of FCA rules (COBS, PRIN, SYSC), Consumer Duty implementation, and risk assessments.

**Use for:**
- File reviews and suitability assessments
- FCA regulatory queries and rule interpretation
- Consumer Duty monitoring and implementation
- Complaints procedures and FOS referrals
- Supervision planning and risk assessments

**Includes:** 2 files (SKILL.md + 1 reference file: file review framework)

---

#### Protection & Mortgages

**[protection-specialist](./protection-specialist/)**
Life insurance, critical illness, and income protection expertise. Covers protection needs analysis, underwriting guidance, trust planning, and business protection.

**Use for:**
- Calculating protection requirements (income replacement, debt coverage)
- Life insurance and critical illness recommendations
- Income protection advice and deferred periods
- Trust planning (discretionary, absolute, split trusts)
- Underwriting queries and medical evidence
- Business protection (keyman, shareholder protection, relevant life)
- Provider comparisons

**Includes:** 10 files (SKILL.md + 9 comprehensive reference files)

---

**[mortgage-adviser](./mortgage-adviser/)**
CeMAP-qualified mortgage adviser for property finance. Provides affordability assessments, mortgage product knowledge, and specialist lending expertise.

**Use for:**
- Affordability calculations and stress testing
- Mortgage type comparisons (fixed, tracker, offset, etc.)
- First-time buyer guidance (LISA, Shared Ownership, 95% LTV)
- Buy-to-let planning and Section 24 tax implications
- Adverse credit scenarios (CCJs, defaults, bankruptcy)
- Remortgage and product transfer advice
- Specialist lending (self-employed, contractors, expats)
- Lender criteria comparison

**Includes:** 10 files (SKILL.md + 9 comprehensive reference files)

---

## Installation

### For Project Use

```bash
# Clone the repository
git clone https://github.com/yourusername/financial-services-skills.git

# Copy UK skills to your project
cp -r financial-services-skills/uk/* /path/to/your/project/

# Or copy individual skills
cp -r financial-services-skills/uk/financial-adviser /path/to/your/project/
```

### For Personal Use

```bash
# macOS/Linux
mkdir -p ~/.claude/skills
cp -r financial-services-skills/uk/financial-adviser ~/.claude/skills/

# Windows
mkdir %USERPROFILE%\.claude\skills
xcopy financial-services-skills\uk\financial-adviser %USERPROFILE%\.claude\skills\financial-adviser\ /E /I
```

## UK Regulatory Context

### FCA Authorization Required

All users must:
- ✅ Hold appropriate qualifications (DipFA, CeMAP, etc.)
- ✅ Have FCA authorisation for relevant activities
- ✅ Meet Training & Competence (T&C) requirements
- ✅ Maintain Professional Indemnity Insurance
- ✅ Follow firm's compliance procedures
- ✅ Act in clients' best interests (Consumer Duty)

### Current Regulatory Framework

**FCA COBS Rules:**
- Conduct of Business Sourcebook
- Client categorization and suitability
- Product disclosure requirements
- Best execution obligations

**Consumer Duty (July 2023+):**
- Act in good faith towards retail customers
- Avoid causing foreseeable harm
- Enable and support customers to pursue financial objectives
- Deliver good outcomes across four areas:
  - Products and services
  - Price and value
  - Consumer understanding
  - Consumer support

**Pension Regulations (2024/25):**
- LTA abolished (April 2024)
- New LSA (£268,275) and LSDBA (£1,073,100)
- Annual allowance: £60,000 (tapered for high earners)
- MPAA: £10,000 after flexible access

**Tax Year 2024/25:**
- Personal allowance: £12,570
- Higher rate threshold: £50,270
- Additional rate threshold: £125,140
- ISA allowance: £20,000
- Capital Gains Tax: £3,000 annual exemption

### Key UK Resources

**Regulatory:**
- FCA Handbook: https://handbook.fca.org.uk
- FCA Consumer Duty: https://www.fca.org.uk/firms/consumer-duty
- Financial Ombudsman Service: https://www.financial-ombudsman.org.uk
- FSCS: https://www.fscs.org.uk

**Tax Information:**
- HMRC: https://www.gov.uk/government/organisations/hm-revenue-customs
- Tax rates: https://www.gov.uk/income-tax-rates
- Pension tax: https://www.gov.uk/tax-on-your-private-pension

**Professional Bodies:**
- Personal Finance Society (PFS): https://www.thepfs.org
- Chartered Insurance Institute (CII): https://www.cii.co.uk
- CEMAP (mortgage qualifications)

## Customization for Your Firm

These skills can be adapted for:

1. **Your CRM/Tech Stack:**
   - Replace Xplan/Intelliflo references with your systems
   - Add firm-specific workflow tools

2. **Your Permissions:**
   - Independent vs restricted basis
   - Product panel modifications
   - Specialist areas (DB transfers, equity release, etc.)

3. **Your Processes:**
   - Firm house style and templates
   - Internal compliance procedures
   - Document management systems

4. **Regional Variations:**
   - Scottish tax rates (already included in tax-rules-2024-25.md)
   - Wales/Northern Ireland specifics
   - Local schemes and programs

## Contributing to UK Skills

We welcome improvements:

- **Regulatory updates** - FCA rule changes, new guidance
- **Tax year updates** - Annual allowance changes (each April)
- **Product updates** - New platforms, providers, lender criteria
- **Additional skills** - Investment managers, client services, technical directors
- **Enhanced reference files** - More detailed frameworks, examples, templates

## Support

For UK financial services questions:
- Check FCA Handbook for authoritative guidance
- Contact your compliance team for firm-specific queries
- Engage professional bodies (PFS, CII) for CPD and support
- Consult specialist advisers for complex cases (DB transfers, IHT, etc.)

## Maintenance Schedule

**Annual Updates (April):**
- Tax allowances and rates
- Pension annual allowance
- ISA limits
- National Insurance thresholds

**Ongoing Monitoring:**
- FCA policy statements and consultations
- Consumer Duty implementation guidance
- Case studies and supervisory notices
- Provider and platform changes

---

**Disclaimer:** These skills provide guidance based on UK regulations as of November 2024. Always verify current rules, apply professional judgment, and follow your firm's compliance procedures. Not a substitute for FCA authorization, professional qualifications, or specialist advice.

---

[← Back to main repository](../README.md)
