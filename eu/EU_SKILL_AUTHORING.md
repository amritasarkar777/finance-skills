# EU Financial Services Skills Authoring Guide

> Jurisdiction-specific guidance for creating Skills covering EU financial services regulations, compliance, and advisory practices.

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)

## Quick Navigation

**⚠️ CRITICAL**: [Calculation Scripts Principle](../CALCULATION_SCRIPTS_PRINCIPLE.md) - **NEVER trust LLM for financial calculations**

**📁 EU Calculation Scripts**: [scripts/README.md](scripts/README.md) - Pension totalisation, PRIIPS costs, target market matching

## EU Regulatory Framework

### EU-Level Regulators and Authorities

**ESMA (European Securities and Markets Authority)**:
- EU securities markets supervisor
- MiFID II implementation and guidelines
- Coordination of National Competent Authorities (NCAs)
- Technical standards and guidance

**EIOPA (European Insurance and Occupational Pensions Authority)**:
- Insurance and pensions supervisor
- IDD (Insurance Distribution Directive) implementation
- Solvency II (insurance capital requirements)
- IORP Directive (occupational pensions)

**EBA (European Banking Authority)**:
- Banking supervision
- Payment Services Directive (PSD2)
- Anti-Money Laundering coordination

**European Commission**:
- Proposes directives and regulations
- Delegates technical standards to ESAs
- Sustainable Finance Action Plan (SFDR, Taxonomy Regulation)

### National Competent Authorities (NCAs)

Each member state has its own NCA implementing EU directives:

**Major NCAs**:
- **BaFin** (Germany): Bundesanstalt für Finanzdienstleistungsaufsicht
- **AMF** (France): Autorité des Marchés Financiers
- **CONSOB** (Italy): Commissione Nazionale per le Società e la Borsa
- **CNMV** (Spain): Comisión Nacional del Mercado de Valores
- **AFM** (Netherlands): Autoriteit Financiële Markten
- **Central Bank of Ireland**: Financial services supervision
- **FMA** (Austria): Finanzmarktaufsicht

**Important**: NCAs implement EU directives with national variations. Always verify specific member state requirements.

## EU Regulations vs Directives

**Regulations** (directly applicable):
- Apply immediately in all member states
- No national transposition needed
- Examples: GDPR, Market Abuse Regulation (MAR), SFDR

**Directives** (require transposition):
- Must be transposed into national law
- Member states have implementation discretion
- Examples: MiFID II, IDD, UCITS, AIFMD
- Transposition creates variations across member states

**Skills authoring implication**: When referencing directives, note that national implementations may vary. Provide EU-level framework and note "check your member state NCA for specific requirements."

## Key EU Financial Services Regulations

### MiFID II (Markets in Financial Instruments Directive II)

**Effective**: January 3, 2018
**Applies to**: Investment firms, banks providing investment services

**Key requirements**:
- Product governance (manufacturers and distributors)
- Suitability and appropriateness assessments
- Best execution
- Inducements and conflicts of interest disclosure
- Transaction reporting
- Investor protection (professional vs retail clients)

**Target markets**: All investment products must have defined target market (positive and negative)

### IDD (Insurance Distribution Directive)

**Effective**: October 1, 2018 (February 23, 2018 for product oversight & governance)
**Applies to**: Insurance distributors, insurance undertakings

**Key requirements**:
- Product oversight & governance (POG)
- Suitability for Insurance-Based Investment Products (IBIPs)
- Appropriateness for complex non-IBIPs
- Conflicts of interest disclosure
- Inducements disclosure (remuneration structure)
- Information requirements (IPID - Insurance Product Information Document)

**IBIPs**: Insurance products with investment component exposed to market fluctuations
- Unit-linked life insurance
- Variable annuities
- With-profits policies
- Index-linked insurance

**Not IBIPs**: Pure protection (term life, whole life with guaranteed returns, health, property)

### SFDR (Sustainable Finance Disclosure Regulation)

**Effective**: March 10, 2021
**Applies to**: Financial market participants (asset managers, advisers)

**Product Classifications**:
- **Article 6**: Products not promoting ESG or sustainability
- **Article 8**: Products promoting environmental or social characteristics
- **Article 9**: Products with sustainable investment objective

**Disclosure requirements**:
- Entity-level (principal adverse impacts, remuneration policies)
- Product-level (sustainability indicators, methodologies)

### PRIIPS Regulation (Packaged Retail Investment and Insurance Products)

**Effective**: January 1, 2018
**Applies to**: Manufacturers of packaged products (funds, structured products, insurance-based investments)

**Key requirement**: KID (Key Information Document)
- Maximum 3 pages (A4)
- Standardized format
- Performance scenarios
- Costs disclosure (Reduction in Yield, total costs)
- Risk indicator (SRI: 1-7 scale)

**Not PRIIPS**: Direct holdings (individual shares, bonds), pension products covered by IORP, basic insurance

### GDPR (General Data Protection Regulation)

**Effective**: May 25, 2018
**Applies to**: All entities processing personal data of EU residents

**Key for financial services**:
- Client consent for data processing
- Right to access, rectification, erasure
- Data breach notification (72 hours)
- Privacy by design
- Data Protection Officer (if processing sensitive data at scale)

## EU-Specific Terminology

Use consistent EU terminology in Skills:

**Investment products**:
- UCITS (Undertakings for Collective Investment in Transferable Securities)
- AIF (Alternative Investment Fund)
- EuVECA (European Venture Capital Fund)
- EuSEF (European Social Entrepreneurship Fund)
- ELTIF (European Long-Term Investment Fund)

**Pension terms**:
- IORP (Institution for Occupational Retirement Provision)
- PEPP (Pan-European Personal Pension Product)
- State pension (varies by member state: Gesetzliche Rente in Germany, Pension de Retraite in France, etc.)
- Pillar 1 (state), Pillar 2 (occupational), Pillar 3 (personal)

**Client categorization**:
- Retail client (highest protection)
- Professional client (per se professional, elective professional)
- Eligible counterparty (lowest protection)

**Regulatory terms**:
- Target market (product governance)
- Execution-only vs advised sales
- Complex vs non-complex products
- Tied agent vs independent intermediary
- Insurance-Based Investment Product (IBIP)

## Managing Multi-Member State Complexity

EU Skills must account for significant variation across 27 member states.

**Pattern 1: EU Framework + National Variations**

```markdown
## MiFID II Suitability Assessment

### EU Framework (MiFID II Article 25)

**Required information** (all member states):
1. Knowledge and experience
2. Financial situation (ability to bear losses)
3. Investment objectives (risk tolerance, return expectations, time horizon)

**Suitability statement required**: Before transaction, explaining why suitable

### National Variations

**Germany (BaFin)**:
- WpHG (Securities Trading Act) implements MiFID II
- Additional requirements: Geeignetheitserklärung (suitability statement) must be provided within specific timeframe
- Product information requirements (WpHG § 63)

**France (AMF)**:
- Additional documentation requirements
- Questionnaire must cover specific items per AMF guidance
- Enhanced disclosure for complex products

**Ireland (Central Bank)**:
- Consumer Protection Code 2012 (in addition to MiFID II)
- Additional suitability requirements
- Cooling-off periods for certain products

**Always verify current NCA requirements for the specific member state.**
```

**Pattern 2: Separate Files per Major Market**

```
eu/mifid-suitability/
├── SKILL.md (EU framework overview)
├── framework/
│   └── mifid-ii-article-25.md (EU-level requirements)
├── germany/
│   ├── bafin-suitability.md
│   └── wphg-requirements.md
├── france/
│   └── amf-suitability.md
├── ireland/
│   └── central-bank-suitability.md
└── netherlands/
    └── afm-suitability.md
```

**Pattern 3: Common Framework with Caveats**

```markdown
## Information to Obtain for Suitability

### All Member States (MiFID II Minimum)

**Knowledge and Experience**:
- Types of products familiar with
- Previous transactions
- Education and profession
- Understanding of risk and returns

### Additional Requirements (Selected Member States)

**Germany**: Must also document client's investment experience over past X years
**France**: Must assess understanding of leverage for complex products
**Spain**: Additional questions for high-risk products

**Check your NCA guidance** for complete requirements.
```

## Suitability Statement Examples

### EU MiFID II Suitability Statement Example

```markdown
SUITABILITY STATEMENT
MiFID II Investment Recommendation

Client: Martina Müller
Date of Birth: 12/05/1978 (Age 46)
Date: 1 March 2025
Adviser: Klaus Schmidt, XYZ Investment Services GmbH
NCA Registration: BaFin #123456 (Germany)

CLASSIFICATION:
Client classification: Retail Client
You have the highest level of investor protection under MiFID II.

RECOMMENDATION:
I recommend you invest €50,000 in the Global Equity UCITS Fund (ISIN: IE00B1ABC123) via a securities account.

This recommendation is based on the information you provided about your investment knowledge, financial situation, and objectives.

WHY THIS IS SUITABLE FOR YOU:

Knowledge and Experience:
You have university education (Master's in Economics) and work as financial controller for a manufacturing company. You have invested in mutual funds for 12 years and hold shares in individual German companies. You understand that investments can rise and fall in value, and that past performance does not guarantee future results. You are familiar with equity funds and understand the risks of equity investing, including potential capital loss.

Assessment: Your knowledge and experience are sufficient for this investment product. You understand equity risk, diversification, and long-term investing principles.

Financial Situation:
Your annual gross income is €85,000. You have €120,000 in savings and investments, own your home (€300,000 value, €150,000 mortgage remaining), and have no high-interest debts. Your monthly expenses including mortgage are €3,500, and you have an emergency fund of €20,000 (six months expenses).

Ability to Bear Losses:
You can afford to invest €50,000 (representing 42% of your liquid assets) and bear potential losses without affecting your standard of living or financial security. You confirmed you could accept portfolio decline of up to 30% without needing to sell or change your lifestyle.

Assessment: You have sufficient financial capacity to bear the risks of this investment.

Investment Objectives:
You seek long-term capital growth over 15-20 years to supplement your state and occupational pension in retirement. You indicated medium to high risk tolerance and willingness to accept short-term volatility for long-term growth. You have no need for income from this investment and do not plan to access these funds before retirement.

Time Horizon: 15-20 years (to age 61-66)
Risk Tolerance: Medium-High (comfortable with volatility and potential 30% drawdowns)
Return Objective: Capital growth exceeding inflation by 4-5% annually
Liquidity Needs: None (separate emergency fund maintained)

Assessment: The Global Equity Fund's investment objective (long-term capital growth through global equity exposure) aligns with your objectives and time horizon.

TARGET MARKET:
This product's target market (defined by the manufacturer under MiFID II product governance) is:
- Retail and professional investors
- Medium to high risk tolerance
- Long-term investment horizon (10+ years)
- Seeking capital growth
- Able to bear capital loss
- Basic to informed knowledge of equity investing

You are within the target market for this product.

PRODUCT INFORMATION:

Global Equity UCITS Fund:
- Investment strategy: Diversified global equity fund (MSCI World benchmark)
- Geographic allocation: 60% North America, 25% Europe, 10% Asia-Pacific, 5% Emerging Markets
- Asset class: 100% equities (no bonds or cash)
- Risk indicator (PRIIPS SRI): 5 (on 1-7 scale) - Medium-high risk
- Recommended holding period: 10+ years
- Liquidity: Daily dealing (can sell any business day)
- Currency: EUR (currency hedging available but not used in this share class)
- UCITS fund: Yes (high diversification, regulated under UCITS V)

COSTS AND CHARGES:

**One-off costs**:
- Entry cost: 0% (no entry charge)
- Exit cost: 0% (no exit charge)

**Ongoing costs** (annual):
- Management fee: 0.45%
- Other costs (custodian, audit, admin): 0.10%
- Total expense ratio (TER): 0.55% (€275 on €50,000 in year 1)
- Transaction costs: 0.08% (estimated, varies with fund trading activity)
- Total ongoing costs: 0.63% (€315 on €50,000 in year 1)

**Depository / Platform costs**:
- Securities account custody fee: 0.15% annually (€75 on €50,000)
- Transaction fee: €10 per purchase (one-time)

**Total costs year 1**: 0.78% + €10 = €400
**Aggregate costs over 15 years** (assuming 5% growth): Approximately €11,500
**Reduction in Yield (RIY)**: 0.78% annually

**Inducements**:
I receive an ongoing commission of 0.20% annually (€100 on €50,000 in year 1) from the fund manager. This creates a conflict of interest as I benefit from recommending this fund. However, my recommendation is based on suitability for your needs and objectives, not on the commission received. I am required under MiFID II to act in your best interests.

RISKS:

Market Risk:
- Fund value will fluctuate with equity markets
- Historical worst 12-month period (2008): -40% for global equities
- You could lose significant capital, especially in short-term
- No capital guarantee or protection

Concentration Risk:
- 100% equity allocation (no bonds for stability)
- Heavy weighting to North America (60%, especially US)
- Economic downturn in US/developed markets would significantly impact fund

Currency Risk:
- Fund invests globally; investments in non-EUR currencies subject to currency fluctuations
- EUR strength/weakness affects returns
- No currency hedging in this share class
- Example: If USD weakens 10% vs EUR, US holdings (60% of fund) decline 10% in EUR terms even if unchanged in USD

Liquidity Risk:
- Fund is UCITS (daily dealing)
- Can sell on any business day under normal market conditions
- In extreme market stress, fund could suspend dealing (rare for UCITS equity funds)

Inflation Risk:
- If fund returns don't exceed inflation, purchasing power declines
- Equities historically provide inflation protection long-term

ALTERNATIVES CONSIDERED:

Alternative 1: Balanced Fund (60% equity, 40% bonds)
- Pros: Lower volatility, more stability from bond allocation
- Cons: Lower expected long-term returns (bonds return less than equities historically)
- Why not recommended: Your medium-high risk tolerance and long time horizon (15-20 years) suit higher equity allocation. You indicated willingness to accept 30% drawdowns.

Alternative 2: Multi-Asset Fund (equities + bonds + real estate + alternatives)
- Pros: Broader diversification across asset classes
- Cons: Higher costs (more complex management), potentially lower returns due to alternatives allocation
- Why not recommended: Additional diversification not necessary given long time horizon; cost not justified

Alternative 3: Regional European Equity Fund
- Pros: Home bias (familiar with European companies), no currency risk from EUR holdings
- Cons: Geographic concentration (Europe only ~15% global market cap), missing diversification
- Why not recommended: Global diversification preferable; reduces single-region risk

Alternative 4: Passive Index Fund (Global Equity)
- Pros: Lower costs (TER ~0.20% vs 0.55%), tracks market benchmark
- Cons: No active management (can't outperform, can't reduce risk in downturns)
- Why not recommended: You indicated slight preference for active management given markets volatility. However, this is viable lower-cost alternative if you prefer passive approach.

SUSTAINABILITY PREFERENCES:

Under SFDR, this fund is classified as **Article 8** (promotes environmental and social characteristics).

You indicated you have no specific sustainability preferences and are comfortable with mainstream funds (both Article 6 and Article 8).

This fund considers ESG factors in investment selection:
- Excludes tobacco, controversial weapons, severe ESG violators
- Integrates ESG analysis into stock selection
- Engagement with companies on ESG issues

If you prefer fund with sustainable investment objective (Article 9), alternative options available (e.g., Global Sustainable Equity Fund). Please advise if you wish to discuss.

AGGREGATION AND ALLOCATION:

Your order will be aggregated with other client orders for execution. This provides best execution (lower transaction costs) but means you may not receive exact price you see when placing order.

Allocation of aggregated orders is fair and transparent (pro-rata allocation based on order size).

EXECUTION VENUE:

Orders executed via XYZ Bank trading desk. We have assessed this provides best execution (best price, costs, speed, likelihood of execution and settlement).

APPROPRIATENESS VS SUITABILITY:

This is **suitability assessment** (advised sale under MiFID II). I have assessed this product is suitable for you based on your knowledge, financial situation, and objectives.

If you were to purchase this product without advice (execution-only), I would conduct appropriateness assessment (knowledge and experience only, not financial situation or objectives).

PERIODIC REVIEW:

As this is an advised investment, I will contact you at least every 24 months to review the continuing suitability of this investment. I recommend annual reviews given market conditions.

Contact me sooner if:
- Your financial situation changes materially
- Your investment objectives change
- Your risk tolerance changes
- You experience major life events

COOLING-OFF PERIOD:

You have 14 days from account opening to cancel without penalty (if applicable under national law - check Germany/BaFin requirements).

INFORMATION PROVIDED TO YOU:

In addition to this suitability statement, you have received:
- [ ] Key Information Document (KID/PRIIPS)
- [ ] Fund prospectus
- [ ] Costs and charges disclosure
- [ ] Information on inducements (commission disclosure)
- [ ] Conflicts of interest policy
- [ ] Client categorization (Retail Client)
- [ ] Best execution policy
- [ ] Information on investor protection (deposit guarantee, investor compensation)

CONFIRMATION:

I confirm that I have:
- Gathered sufficient information about your knowledge, financial situation, and objectives
- Assessed this product is suitable for you
- Explained the recommendation to you
- Provided opportunity for you to ask questions
- Explained the risks involved
- Disclosed costs and any conflicts of interest

You should only proceed if you:
- Understand the product and its risks
- Are comfortable with potential capital loss (up to 30% in severe markets)
- Confirm the information you provided is accurate and complete
- Have no remaining questions

Do you wish to proceed with this investment?

Client signature: _________________ Date: _______
Adviser signature: _________________ Date: _______

---

**Regulatory Information**:
XYZ Investment Services GmbH is licensed by BaFin (Germany) under license #123456. Registered office: [address]. Complaints: [email]. Ombudsman: [contact]. Investor compensation: [scheme details].

This suitability statement is required under MiFID II Article 25. Keep this document for your records.
```

## EU Compliance Workflows

### Product Governance - Distributor Review

```markdown
## Product Governance - Distributor Review (MiFID II / IDD)

**Requirement**: Distributors must understand manufacturer's target market and distribute products appropriately

Copy this workflow:

```
Product Governance - Distributor Review:
- [ ] Step 1: Obtain target market information from manufacturer
- [ ] Step 2: Assess product understanding
- [ ] Step 3: Define distributor target market
- [ ] Step 4: Align distribution strategy
- [ ] Step 5: Monitor sales vs target market
- [ ] Step 6: Report to manufacturer
- [ ] Step 7: Annual product review
```

**Step 1: Obtain Target Market Information**

Request from manufacturer (fund manager, insurance company, structured product issuer):
- Target market description (positive target market)
- Negative target market (who product NOT suitable for)
- Product costs and charges
- Distribution strategy (appropriate channels)
- Circumstances triggering product review

**Format**: Typically European MiFID Template (EMT) for investments, or EIOPA template for insurance

**Step 2: Assess Product Understanding**

Review manufacturer's information and assess:
- [ ] Do we understand the product features and risks?
- [ ] Do we understand the target market definition?
- [ ] Is target market clearly defined with sufficient detail?
- [ ] Do we have product training materials?
- [ ] Do our advisers have competence to advise on this product?

**If unclear**: Request additional information from manufacturer before distributing

**Step 3: Define Distributor Target Market**

Determine your firm's target market (may be subset of manufacturer's):

**Example**:
```
Manufacturer Target Market: All retail investors, medium risk tolerance, 10+ year horizon

Distributor Target Market (subset):
- Retail investors with €50,000+ investable assets
- Medium risk tolerance (confirmed via risk questionnaire)
- 10+ year horizon
- Seeking advised sales (we don't offer execution-only for this product)
- Residing in Germany, Austria, Netherlands (our licensed markets)

Rationale:
- Our business model focuses on advised wealth management for clients with €50k+ assets
- We distribute in DE/AT/NL only (our firm licenses)
- Our advisers are trained to assess suitability, not appropriateness
```

**Document** your target market determination and rationale

**Step 4: Align Distribution Strategy**

Ensure sales process matches target market:

**Distribution channels**:
- Advised sales (full suitability assessment)
- Execution-only (appropriateness for complex products, or no assessment for non-complex)
- Digital/robo-advice
- Face-to-face advice

**Sales process**:
- Use suitability questionnaire covering knowledge, financial situation, objectives
- Check client profile vs product target market before recommending
- System controls (flag if client outside target market)
- Suitability statement generation
- Warnings if outside target market

**Staff training**:
- Product features and risks training
- Target market understanding
- Suitability assessment skills
- System for tracking training completion

**Step 5: Monitor Sales vs Target Market**

**Monthly or quarterly**:
Generate report showing:
- Total sales of product
- Sales to clients within target market
- Sales to clients outside target market (with reason)
- Average client profile (age, risk tolerance, horizon)

**Investigate**:
- **High proportion outside target market** (>10%): Why? Training issue? Product issue? Inappropriate sales?
- **Specific adviser patterns**: Does one adviser sell disproportionately outside target market?

**Example report**:

```
Product: Global Equity Fund (High Risk, Long Horizon)
Period: Q1 2025

Total Sales: 45 clients, €2,250,000
Within target market: 38 clients (84%), €1,900,000
Outside target market: 7 clients (16%), €350,000

Outside Target Market Breakdown:
- 3 clients: Short horizon (5-7 years vs 10+ target)
  - Reason: Client requested, understood mismatch, documented rationale
- 2 clients: Low-medium risk tolerance (vs medium-high target)
  - Reason: Product represents 10% of portfolio, overall allocation appropriate
- 2 clients: Limited knowledge
  - ACTION REQUIRED: Review suitability, consider if mis-selling

Action Items:
- Review 2 limited-knowledge sales (files #1234, #1235)
- Retrain Adviser B on target market matching (3 of 7 outside-target sales)
- Consider if product target market appropriately defined
```

**Step 6: Report to Manufacturer**

**Frequency**: At least annually, or more frequently if material information

**Information to provide manufacturer**:
- Sales volume and client types
- Sales within vs outside target market
- Customer complaints related to product
- Product performance vs expectations
- Any concerns about product features or target market definition
- Market intelligence (competitor products, client feedback)

**Purpose**: Manufacturer uses distributor feedback to review product governance and target market

**Step 7: Annual Product Review**

**At least annually**, review each product distributed:

**Review questions**:
- [ ] Is product still suitable for our client base?
- [ ] Are we selling predominantly within target market?
- [ ] Have there been material complaints?
- [ ] Has product performance been as expected?
- [ ] Are costs reasonable and competitive?
- [ ] Has manufacturer changed target market or features?
- [ ] Do we still understand product and risks?
- [ ] Are our advisers still competent to advise on this product?

**Outcomes**:
- **Continue distribution**: No changes needed
- **Modify distribution**: Change target market, add warnings, enhance training
- **Cease distribution**: Remove from product list, inform existing clients, suggest alternatives

**Document** annual review findings and decisions
```

## EU Calculation Scripts

**⚠️ CRITICAL PRINCIPLE: NEVER trust LLM for financial calculations**

See [Calculation Scripts Principle](../CALCULATION_SCRIPTS_PRINCIPLE.md) for complete explanation.

### Available Scripts

All EU financial calculation scripts are in **`scripts/`** directory. See [scripts/README.md](scripts/README.md) for complete documentation.

**Pension calculations** (COMING SOON):
- `pension_needs.py` - Pension needs analysis (adaptable to member states)
- `pension_totalisation.py` - Cross-border pension calculation (EU Reg 883/2004)
- `pepp_calculator.py` - Pan-European Pension Product projections

**Tax calculations** (COMING SOON):
- `tax_calculator.py` - Multi-member state income tax
- `capital_gains_calculator.py` - CGT by member state
- `wealth_tax_calculator.py` - Wealth tax (ES, FR, CH)

**Product governance & costs** (COMING SOON):
- `target_market_match.py` - Client vs target market matching
- `priips_kid_costs.py` - PRIIPS cost calculations (RIY, total costs)
- `mifid_costs_charges.py` - MiFID II costs and charges disclosure

**Sustainability** (COMING SOON):
- `sfdr_pai_calculator.py` - Principal Adverse Impacts (PAI) calculation
- `taxonomy_alignment.py` - EU Taxonomy alignment calculation

**Investment calculations** (COMING SOON):
- `ucits_risk_calculator.py` - UCITS risk metrics (SRRI, VaR)
- `aifm_leverage_calculator.py` - AIFM leverage calculation
- `suitability_score.py` - Quantitative suitability scoring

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
  --member-state [DE/FR/IT/etc] \
  --output pension_analysis.json
```

**Review the output**:

The script produces detailed analysis including:
- Required pension pot value
- Annual/monthly contributions needed
- State pension estimate (member state specific)
- Tax treatment
- Verification results

Only proceed if `verification.verification_passed` is `true`.

**Explain to client**:

Use values from JSON output to explain the retirement plan.

**DO NOT**:
- ❌ Generate your own calculation code
- ❌ Calculate values directly
- ❌ Modify the script without testing
```

### EU-Specific Calculation Considerations

**Multi-Member State Complexity**:
- 27 member states with different rules
- Scripts must support `--member-state` parameter
- Document which member states are supported
- For unsupported states, refer to NCA guidance

**Regulations vs Directives**:
- **Regulations** (MiFID II, PRIIPS, SFDR): Same calculation across all member states
- **Directives** (IDD, Pensions): Member states transpose differently, scripts must handle variations

**Cross-Border Scenarios**:
- Pension totalisation: Client worked in multiple member states
- Scripts implement EU Regulation 883/2004 coordination rules
- Pro-rata calculation method required

**Language and Currency**:
- Scripts output in English
- Regulatory references in original language + English translation
- Support EUR and member state currencies (PLN, SEK, DKK, etc.)
- Use `--currency` parameter

**Product Governance - Target Market Matching**:
- MiFID II/IDD require assessment of 6 target market dimensions
- Scripts calculate compatibility score (Compatible/Neutral/Negative)
- Output must be documented in suitability report

**PRIIPS KID Costs**:
- Reduction in Yield (RIY) calculation per Delegated Regulation (EU) 2017/653
- Scripts must implement exact EU methodology (no variations)
- Critical for regulatory compliance

**Sustainability Calculations (SFDR)**:
- Principal Adverse Impacts (PAI) calculation
- 14 mandatory PAI indicators + optional indicators
- Taxonomy alignment calculation (6 environmental objectives)
- Scripts implement Delegated Regulation (EU) 2022/1288 formulas

### Example: Target Market Matching Script

```markdown
## Assess Target Market Match

**IMPORTANT**: Do NOT assess target market match manually. ALWAYS use the script.

**Run the calculation**:

```bash
python scripts/target_market_match.py \
  --product-target-market product_tm.json \
  --client-profile client.json \
  --output match_assessment.json
```

**Input format** (`product_tm.json`):
```json
{
  "client_type": ["retail", "professional"],
  "knowledge_experience": ["informed", "advanced"],
  "financial_situation": ["can_bear_limited_loss", "can_bear_total_loss"],
  "risk_tolerance": ["medium-high", "high"],
  "objectives_needs": ["growth", "long_term"],
  "distribution_strategy": ["advised"]
}
```

**Output** (`match_assessment.json`):
```json
{
  "overall_match": "compatible",
  "dimension_matches": {
    "client_type": "compatible",
    "knowledge_experience": "compatible",
    "financial_situation": "neutral",
    "risk_tolerance": "compatible",
    "objectives_needs": "compatible",
    "distribution_strategy": "compatible"
  },
  "explanation": "Client profile matches 5 of 6 target market dimensions...",
  "recommendation": "Product suitable for client"
}
```

**Explain to client**:

Document in suitability report:
- Target market assessment result
- Which dimensions match
- If "neutral" or "negative", explain why product still suitable (if applicable)
- MiFID II Article 25 compliance

**DO NOT manually assess target market match - use the script.**
```

## Resources

### EU Regulatory Sources

**EU Authorities**:
- **ESMA**: [www.esma.europa.eu](https://www.esma.europa.eu)
  - MiFID II Q&As, Guidelines, Technical Standards
- **EIOPA**: [www.eiopa.europa.eu](https://www.eiopa.europa.eu)
  - IDD Guidelines, IORP, PEPP
- **European Commission**: [ec.europa.eu/info/business-economy-euro/banking-and-finance](https://ec.europa.eu/info/business-economy-euro/banking-and-finance)

**National Competent Authorities**:
- **BaFin** (Germany): [www.bafin.de](https://www.bafin.de/EN)
- **AMF** (France): [www.amf-france.org](https://www.amf-france.org/en)
- **CONSOB** (Italy): [www.consob.it](https://www.consob.it/web/consob-and-its-activities/homepage)
- **CNMV** (Spain): [www.cnmv.es](https://www.cnmv.es/portal/home.aspx?lang=en)
- **AFM** (Netherlands): [www.afm.nl](https://www.afm.nl/en)
- **Central Bank of Ireland**: [www.centralbank.ie](https://www.centralbank.ie)

**Legislative Sources**:
- **EUR-Lex**: [eur-lex.europa.eu](https://eur-lex.europa.eu) - Official EU law database
  - MiFID II: Directive 2014/65/EU
  - IDD: Directive 2016/97/EU
  - PRIIPS: Regulation 1286/2014
  - SFDR: Regulation 2019/2088

---

**Return to**: [Main Financial Services Skills Authoring Guide](../FINANCIAL_SERVICES_SKILL_AUTHORING.md)
