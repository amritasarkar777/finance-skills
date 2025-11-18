# EU Financial Services Skills

Professional Claude skills for MiFID II and jurisdiction-specific financial services regulations in the European Union.

## 🇪🇺 EU Skills Overview

**Regulatory Framework:** MiFID II, IDD, SFDR, National Competent Authorities
**Current for:** 2024 EU regulations
**Updated:** November 2024

### Available Skills (4)

#### Investment Advisory

**[investment-adviser](./investment-adviser/)**
EU Investment Adviser with MiFID II and national competent authority expertise. Provides portfolio management, independent investment advice, and product distribution following Markets in Financial Instruments Directive.

**Use for:**
- Suitability and appropriateness assessments
- Client categorization (retail, professional, eligible counterparty)
- Product governance and target market analysis
- Costs, charges, and inducements disclosures (ex-ante and ex-post)
- Best execution obligations and RTS 28 reporting
- Cross-border passporting (FOS and FOE)
- ESG integration and sustainability preferences (SFDR)
- Independent vs non-independent advice

**Includes:** 1 file (comprehensive SKILL.md covering MiFID II framework)

**Key Regulations:**
- MiFID II (Markets in Financial Instruments Directive II)
- SFDR (Sustainable Finance Disclosure Regulation)
- Product governance requirements
- Inducements and conflicts rules
- Cross-border passporting

**National Competent Authorities:**
- Germany: BaFin
- France: AMF, ACPR
- Ireland: Central Bank of Ireland
- Netherlands: AFM, DNB
- Spain: CNMV
- Italy: CONSOB

---

#### Compliance Officer (MiFID II / IDD)

**[compliance-officer](./compliance-officer/)**
EU Compliance Officer for MiFID II investment firms and IDD insurance distributors. Implements compliance frameworks, ensures National Competent Authority reporting, conducts product governance oversight, manages suitability and appropriateness testing, reviews marketing and inducements, coordinates cross-border passporting compliance, implements GDPR data protection, and conducts AML monitoring.

**Use for:**
- MiFID II/IDD compliance program design and implementation
- Product governance oversight (manufacturers and distributors)
- Suitability and appropriateness assessment monitoring
- Costs and charges disclosure compliance (ex-ante and ex-post)
- Inducements and conflicts of interest management
- Cross-border passporting compliance (FOS and FOE)
- NCA reporting and inspection preparation
- AML compliance (5AMLD/6AMLD)
- GDPR data protection implementation
- Marketing and communications review
- ESMA guideline interpretation and implementation

**Includes:** 1 comprehensive file covering MiFID II Article 22 compliance function, IDD requirements, and multi-jurisdictional coordination

**Key Responsibilities:**
- Article 22 MiFID II compliance function requirements
- Product governance monitoring (Article 24/25)
- Suitability report reviews (ESMA Guidelines May 2018)
- Costs disclosure accuracy verification
- Independent advice vs non-independent advice compliance
- NCA inspection preparation and follow-up

---

#### Pension Adviser (EU Cross-Border)

**[pension-adviser](./pension-adviser/)**
EU Pension Adviser with expertise in member state pension systems, workplace pensions (IORPs), state pensions, cross-border retirement planning, and pension portability across EU. Advises on defined contribution schemes, pillar structures (state/occupational/personal), retirement age planning, tax treatment variations by country, PEPP, and expatriate pension coordination.

**Use for:**
- Cross-border retirement planning (multiple EU countries)
- Three-pillar pension model navigation (state, occupational, personal)
- IORP Directive compliance (Institutions for Occupational Retirement Provision)
- PEPP product recommendations (Pan-European Personal Pension)
- Member state pension system analysis (Germany, France, Netherlands, Ireland, Spain)
- Social Security coordination (Regulation 883/2004 totalisation)
- Pension portability across borders
- Tax-efficient withdrawal strategies by country
- Expatriate pension consolidation
- Occupational pension target market assessment

**Includes:** 1 comprehensive file covering all EU member state pension systems, IORP II governance, and cross-border planning

**Key Topics:**
- **Germany**: State pension (earnings points), Betriebliche Altersversorgung, Riester-Rente, Rürup-Rente
- **France**: AGIRC-ARRCO, comprehensive state pension (50-75% replacement rate)
- **Netherlands**: AOW (flat-rate €1,300/month), mandatory occupational pensions (~90% coverage)
- **Ireland**: State pension €277/week, PRSAs, auto-enrollment 2024
- **Spain**: Average €1,200/month state pension, growing DC plans
- **IORP II**: Governance, risk management, cross-border IORPs
- **PEPP**: 1% fee cap, portability across EU, standardized KID, launched 2022

---

#### Insurance Adviser (IDD Compliance)

**[insurance-adviser](./insurance-adviser/)**
EU Insurance Adviser specializing in IDD compliance for life, health, property, and insurance-based investment products (IBIPs). Advises on insurance needs analysis across member states, explains policy types, navigates professional requirements (knowledge, competence, good repute), implements product oversight and governance, manages conflicts of interest and inducements, and coordinates cross-border insurance contracts.

**Use for:**
- IDD (Insurance Distribution Directive) compliance implementation
- Insurance-based investment products (IBIPs) suitability assessments
- Product oversight and governance for insurance distributors
- Professional requirements compliance (15 hours CPD, knowledge and competence)
- Cross-border insurance distribution (FPS and FOE)
- Conflicts of interest and inducements disclosure for insurance
- Cross-selling and bundling compliance (Article 24 IDD)
- IPID (Insurance Product Information Document) preparation
- Life insurance planning (term, whole life, unit-linked, endowment)
- Health insurance across EU (substitutive, complementary, supplementary models)
- Member state insurance market navigation (Germany, France, Ireland, Netherlands, Spain)

**Includes:** 1 comprehensive file covering IDD requirements, IBIPs MiFID-like rules, and member state insurance markets

**Key Topics:**
- **IDD Requirements**: Professional requirements, IBIP suitability, product governance
- **IBIPs**: Unit-linked life insurance, index-linked annuities, with-profits policies
- **Suitability**: Knowledge/experience, financial situation, investment objectives
- **Product Governance**: Target market identification, distribution strategy, monitoring
- **Cross-Selling**: Article 24 restrictions on bundling insurance with other products
- **Member States**: BaFin (Germany), ACPR (France), Central Bank (Ireland), AFM (Netherlands), DGS (Spain)
- **Professional Indemnity**: €1-2 million coverage requirements

---

## Installation

### For Project Use

```bash
# Clone the repository
git clone https://github.com/yourusername/financial-services-skills.git

# Copy EU skills to your project
cp -r financial-services-skills/eu/* /path/to/your/project/

# Or copy individual skills
cp -r financial-services-skills/eu/investment-adviser /path/to/your/project/
cp -r financial-services-skills/eu/compliance-officer /path/to/your/project/
cp -r financial-services-skills/eu/pension-adviser /path/to/your/project/
cp -r financial-services-skills/eu/insurance-adviser /path/to/your/project/
```

### For Personal Use

```bash
# macOS/Linux
mkdir -p ~/.claude/skills
cp -r financial-services-skills/eu/investment-adviser ~/.claude/skills/

# Windows
mkdir %USERPROFILE%\.claude\skills
xcopy financial-services-skills\eu\investment-adviser %USERPROFILE%\.claude\skills\investment-adviser\ /E /I
```

## EU Regulatory Context

### MiFID II Framework

**Markets in Financial Instruments Directive II:**
- Effective: January 3, 2018
- Applies to: Investment firms, credit institutions providing investment services, trading venues
- Objectives: Investor protection, market transparency, fair competition
- Implementation: Directive (not regulation), implemented via national laws

**Investment Services Covered:**
1. Reception and transmission of orders
2. Execution of orders on behalf of clients
3. Dealing on own account
4. Portfolio management
5. Investment advice
6. Underwriting and placing
7. Operation of MTFs/OTFs

**Client Categories:**
- **Retail**: Highest protection (suitability, appropriateness, full disclosures)
- **Professional**: Medium protection (per se or elective)
- **Eligible Counterparty**: Lowest protection (certain services only)

### ESMA (European Securities and Markets Authority)

**Role:**
- Develop technical standards for MiFID II
- Ensure consistent application across EU
- Coordinate between National Competent Authorities
- Issue guidelines and Q&As

**Website:** https://www.esma.europa.eu

### National Implementation

**Important Note**: MiFID II implemented differently across member states

**Always verify:**
- National laws and regulations
- NCA-specific guidance and interpretations
- Local market practices
- Language and disclosure requirements
- Additional retail protections (some member states add stricter rules)

### Authorization Required

Users must:
- ✅ Be authorized by National Competent Authority
- ✅ Meet local professional qualification requirements (varies by member state)
- ✅ Maintain professional indemnity insurance
- ✅ Comply with MiFID II and national laws
- ✅ Implement compliance programs and governance
- ✅ Conduct suitability/appropriateness assessments as required

## Current Regulatory Framework (2024)

### MiFID II Core Principles

**Investor Protection:**
- Act honestly, fairly, and professionally in client's best interest
- Provide appropriate information (clear, fair, not misleading)
- Understand products and services offered
- Assess suitability and appropriateness

**Conflicts of Interest:**
- Identify and manage conflicts
- Disclose conflicts that cannot be avoided
- Prioritize client interests

**Product Governance:**
- Identify target market (manufacturers)
- Ensure distribution aligned with target market (distributors)
- Regular product reviews

### Costs and Charges Disclosure

**Ex-Ante (Before Transaction):**
- All costs and charges (product + distribution)
- Aggregated as % and monetary amount
- Impact on return illustration

**Ex-Post (After Transaction):**
- Annual statement of actual costs paid
- Portfolio statement with performance and total costs

**Inducements:**
- Generally prohibited for independent advice
- Allowed for non-independent if disclosed and enhance service quality
- Minor non-monetary benefits acceptable

### ESG and Sustainability (SFDR)

**Sustainable Finance Disclosure Regulation (Effective March 2021):**

**Fund Classifications:**
- **Article 6**: Standard funds (no sustainability focus)
- **Article 8**: Promotes environmental/social characteristics
- **Article 9**: Has sustainable investment as objective

**Sustainability Preferences (MiFID II Amendment, August 2022):**
- Include in suitability assessment
- Minimum proportion of sustainable investments
- Article 8/9 fund preferences
- Principal adverse impacts (PAI) considerations

### Cross-Border Services (Passporting)

**EU Passporting Rights:**
- Freedom of Services (FOS): Cross-border without physical presence
- Freedom of Establishment (FOE): Establish branch in another member state

**Process:**
- Notify home NCA
- Home NCA notifies host NCA
- Can begin after notification period (1-2 months)

**Post-Brexit:**
- UK no longer part of EU passporting
- UK firms need EU authorization or rely on third-country provisions
- EU firms need UK authorization (Temporary Permissions Regime ended)

## Planned Skills (Coming Soon)

**Investment Services:**
- Portfolio Manager - Discretionary management, MiFID II obligations
- Wealth Manager - HNWI strategies, cross-border planning, tax efficiency
- Financial Planner - Comprehensive planning (EU-wide and member state specific)

**Banking & Lending:**
- Mortgage Adviser - Residential mortgages, MCD (Mortgage Credit Directive)
- Consumer Credit Adviser - Consumer Credit Directive compliance

**Specialized Compliance:**
- AML Specialist - 5AMLD/6AMLD compliance, transaction monitoring
- GDPR Compliance - Financial services data protection

**ESG:**
- ESG Adviser - Sustainable finance, SFDR Article 8/9 funds, impact investing
- Green Finance Specialist - EU Taxonomy, green bonds, climate risk

## Member State Variations

### Germany
- **Regulator**: BaFin (Bundesanstalt für Finanzdienstleistungsaufsicht)
- **Language**: German required for retail clients
- **Additional Rules**: BaFin guidance on costs/charges, distribution

### France
- **Regulators**: AMF (securities), ACPR (insurance/banking)
- **Language**: French required for retail clients
- **Additional Rules**: AMF Position-Recommendations

### Ireland
- **Regulator**: Central Bank of Ireland
- **Language**: English
- **Note**: Major EU fund domicile, many passporting firms

### Netherlands
- **Regulators**: AFM (conduct), DNB (prudential)
- **Language**: Dutch required for retail clients
- **Additional Rules**: Duty of care requirements

### Spain
- **Regulator**: CNMV (Comisión Nacional del Mercado de Valores)
- **Language**: Spanish required for retail clients
- **Note**: Strong retail investor protection culture

### Italy
- **Regulator**: CONSOB (Commissione Nazionale per le Società e la Borsa)
- **Language**: Italian required for retail clients
- **Additional Rules**: MiFID questionnaires, specific disclosures

## Key EU Resources

**Regulatory:**
- ESMA: https://www.esma.europa.eu
- European Commission (Financial Services): https://ec.europa.eu/info/business-economy-euro/banking-and-finance_en
- EBA (European Banking Authority): https://www.eba.europa.eu
- EIOPA (Insurance/Pensions): https://www.eiopa.europa.eu

**National Regulators:**
- BaFin (Germany): https://www.bafin.de
- AMF (France): https://www.amf-france.org
- Central Bank of Ireland: https://www.centralbank.ie
- AFM (Netherlands): https://www.afm.nl
- CNMV (Spain): https://www.cnmv.es
- CONSOB (Italy): https://www.consob.it

**Professional Development:**
- EFFAS (European Federation of Financial Analysts Societies)
- EFPA (European Financial Planning Association)
- National professional bodies (varies by member state)

## Contributing to EU Skills

We welcome contributions! To contribute:

1. Specify which member state(s) the skill applies to
2. Ensure compliance with both MiFID II/EU directives and national law
3. Include appropriate qualifications required (varies by member state)
4. Reference both EU and national regulatory sources
5. Consider cross-border implications and passporting
6. Provide translations if appropriate
7. Note any ESMA Q&As or national guidance

## Maintenance Schedule

**EU-Level Updates (Ongoing):**
- ESMA technical standards and guidelines
- MiFID II/IDD amendments
- SFDR implementation and guidance
- EU Taxonomy updates

**Member State Updates (Varies):**
- National law changes
- NCA guidance and position papers
- Local market practice developments

**Annual Reviews:**
- RTS 28 reporting requirements
- Cost/charges disclosure templates
- Product governance processes

---

**Disclaimer:** These skills provide guidance based on EU MiFID II and related regulations as of November 2024. MiFID II is implemented via national laws which vary by member state. Always verify national implementation, obtain appropriate authorization from your NCA, and apply professional judgment. Not a substitute for national authorization or legal/compliance advice.

---

[← Back to main repository](../README.md)
