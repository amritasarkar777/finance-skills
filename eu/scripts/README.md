# EU Financial Calculation Scripts

**⚠️ CRITICAL**: NEVER trust the LLM for financial calculations. ALWAYS use these validated scripts.

## Why Scripts Are Required

LLMs can make subtle calculation errors that produce plausible-looking but incorrect results. In financial services, this is unacceptable because:

- Client advice based on wrong calculations causes financial harm
- Regulatory compliance (MiFID II, IDD) requires accurate, auditable calculations
- Product governance requires accurate target market assessments
- Errors compound over decades in pension/investment planning

See [../../CALCULATION_SCRIPTS_PRINCIPLE.md](../../CALCULATION_SCRIPTS_PRINCIPLE.md) for complete explanation.

## Available Scripts

### Pension Planning

**`pension_needs.py`** - Comprehensive pension needs analysis (COMING SOON)
- Calculates required pension pot (adaptable to member state rules)
- Integrates state pension estimation (varies by member state)
- Accounts for pillar system (Pillar 1: state, Pillar 2: occupational, Pillar 3: private)
- Self-verifies using alternative calculation method
- Handles edge cases (zero real return, negative returns, etc.)

**`pension_totalisation.py`** - Cross-border pension calculation (COMING SOON)
- EU Regulation 883/2004 and 987/2009 (social security coordination)
- Calculates pension rights across multiple member states
- Pro-rata calculation method
- Aggregation of insurance periods
- Competent state determination

**`pepp_calculator.py`** - Pan-European Pension Product projections (COMING SOON)
- PEPP Regulation (EU) 2019/1238 calculations
- Cost impact analysis
- Projection scenarios (favorable, moderate, unfavorable)
- Accumulation and decumulation phases

### Tax Planning

**`tax_calculator.py`** - Multi-member state tax (COMING SOON)
- Supports major EU member states (DE, FR, IT, ES, NL, IE, etc.)
- Income tax calculations by member state
- Double taxation treaty considerations
- Identifies which member state calculator to use

**`capital_gains_calculator.py`** - CGT calculation (COMING SOON)
- Member state variations (rates, exemptions, holding periods)
- Germany: Speculative gains, partial income assessment
- France: PFU (flat tax) vs progressive rates
- Cross-border considerations

**`wealth_tax_calculator.py`** - Wealth tax (COMING SOON)
- Spain: Impuesto sobre el Patrimonio
- France: Impôt sur la Fortune Immobilière (IFI)
- Switzerland: Cantonal wealth taxes
- Thresholds and progressive rates

### Product Governance & Costs

**`target_market_match.py`** - Client vs target market matching (COMING SOON)
- MiFID II product governance (Delegated Directive 2017/593)
- IDD product oversight (Delegated Regulation 2017/2359)
- Matches client profile against target market dimensions:
  - Client type (retail, professional, eligible counterparty)
  - Knowledge and experience
  - Financial situation (ability to bear losses)
  - Risk tolerance and capacity
  - Objectives and needs
- Outputs: compatible, neutral, or negative match

**`priips_kid_costs.py`** - PRIIPS cost calculations (COMING SOON)
- PRIIPs Regulation (EU) No 1286/2014
- Reduction in Yield (RIY) calculation
- Total costs over recommended holding period
- Entry costs, exit costs, ongoing costs, incidental costs
- Supports insurance-based investment products (IBIPs)

**`mifid_costs_charges.py`** - MiFID II costs and charges (COMING SOON)
- MiFID II Article 24(4) and Delegated Directive 2017/593
- Ex-ante cost disclosure
- Ex-post cost reporting
- Aggregated costs illustration
- Impact on return illustration

### Investment Calculations

**`ucits_risk_calculator.py`** - UCITS risk metrics (COMING SOON)
- UCITS Directive 2014/91/EU (UCITS V)
- Synthetic Risk and Reward Indicator (SRRI)
- VaR (Value at Risk) calculations
- Liquidity risk metrics
- Counterparty risk

**`aifm_leverage_calculator.py`** - AIFM leverage calculation (COMING SOON)
- AIFMD (Directive 2011/61/EU) leverage calculations
- Gross method and commitment method
- Leverage limits by AIF type
- Disclosure requirements

### Suitability Assessment

**`suitability_score.py`** - Quantitative suitability scoring (COMING SOON)
- MiFID II Article 25 suitability requirements
- IDD Article 30 suitability requirements
- Scores match between:
  - Product characteristics
  - Client profile (risk, objectives, knowledge, financial situation)
- Outputs numeric suitability score with explanation

### Sustainability (SFDR)

**`sfdr_pai_calculator.py`** - Principal Adverse Impacts (COMING SOON)
- SFDR (Regulation (EU) 2019/2088) Article 4 calculations
- 14 mandatory PAI indicators (climate, environmental, social)
- Additional opt-in indicators
- Portfolio-level PAI calculation

**`taxonomy_alignment.py`** - EU Taxonomy alignment (COMING SOON)
- Taxonomy Regulation (EU) 2020/852
- Alignment calculation (environmental objectives)
- Minimum safeguards
- Do No Significant Harm (DNSH) assessment

## Script Design Standards

All scripts in this directory follow these standards:

### 1. Input Validation
Every script validates inputs and raises `ValueError` for invalid parameters:
- Negative values where inappropriate
- Out-of-range values (age, rates, etc.)
- Logical inconsistencies (retirement age before current age)
- Member state validation (supported member states only)

### 2. Edge Case Handling
Explicit handling of edge cases:
- Zero returns (no compounding)
- Negative returns (portfolio depletion)
- Division by zero
- Boundary conditions
- Cross-border scenarios

### 3. Self-Verification
Alternative calculation method to verify results:
- Reverse calculations
- Cross-checks with known formulas
- Tolerance checking (typically 1% or 0.01%)

### 4. Verbose Output
JSON output includes:
- All inputs (including member state)
- Intermediate calculations
- Final results
- Verification results
- Warnings and alerts
- Regulatory references

### 5. Current Year Limits
Uses current member state limits (varies by country):
- Pension contribution limits
- Tax brackets and rates
- Capital gains tax rates
- Wealth tax thresholds
- PRIIPS/MiFID cost disclosure requirements

**Update annually** when member states release new limits (timing varies by country).

### 6. Documentation
Every script includes:
- Detailed docstring explaining what it calculates
- Formulas used
- EU regulation/directive references (with article numbers)
- Member state variations documented
- Assumptions made
- Limitations
- Usage examples

### 7. Testing
Every script has corresponding test file:
- `test_pension_needs.py`
- Tests basic cases, edge cases, invalid inputs
- Tests across multiple member states where applicable
- Verifies calculation accuracy
- Run with: `python -m unittest test_[script_name].py`

## How to Use in Skills

**In SKILL.md, ALWAYS follow this pattern**:

```markdown
## Pension Needs Analysis

**IMPORTANT**: Do NOT calculate pension needs yourself. ALWAYS use the script.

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

Use values from JSON output to explain:
- [Explain future income need]
- [Explain required contributions]
- [Explain member state specific rules]
- [Explain assumptions]
- [Discuss warnings]

**DO NOT**:
- ❌ Generate your own calculation code
- ❌ Calculate values directly
- ❌ Modify the script without testing
```

## Installation

**Requirements**:
```
Python 3.8+
No external dependencies (uses stdlib only)
```

**Setup**:
```bash
# No installation needed - scripts use Python stdlib only
# Just ensure Python 3.8+ is available

python --version  # Should be 3.8 or higher
```

## Testing

**Run all tests**:
```bash
python -m unittest discover -s . -p "test_*.py"
```

**Run specific test**:
```bash
python -m unittest test_pension_needs.py
```

**Expected output**:
```
...........
----------------------------------------------------------------------
Ran 11 tests in 0.023s

OK
```

## Contributing

**When adding new scripts**:

1. Follow the design standards above
2. Include comprehensive docstring with EU regulation references
3. Validate all inputs (including member state)
4. Handle edge cases explicitly
5. Self-verify calculations
6. Output verbose JSON results with regulatory references
7. Document member state variations
8. Create corresponding test file
9. Test thoroughly before deployment
10. Update this README

**Before committing**:
- Run all tests: `python -m unittest discover`
- Verify all tests pass
- Check that verification passes in output
- Test edge cases manually
- Test across multiple member states where applicable

## Maintenance

**Annual updates required**:

1. **January-March**: Member states announce new tax year limits (timing varies)
2. **Update scripts**: Modify limits for affected member states
3. **Test**: Run all tests with new limits
4. **Verify**: Manually check key calculations
5. **Deploy**: Update production scripts

**Quarterly checks**:
- ESMA regulatory updates (Q methodology, supervisory briefings)
- EIOPA regulatory updates (supervisory statements, opinions)
- EBA updates (if relevant for banking products)
- NCA updates (member state specific)
- Review for any formula changes or new requirements

## EU-Specific Considerations

### Multi-Member State Complexity

**Problem**: 27 member states with different rules

**Solution patterns**:

1. **Core EU Framework + National Variations**
   - Script implements EU regulation (harmonized)
   - Flags for member state variations
   - Example: MiFID II suitability (harmonized) + BaFin additional requirements (Germany)

2. **Member State Selection**
   - Script supports 5-10 major member states
   - `--member-state` parameter required
   - Example: Tax calculations (DE, FR, IT, ES, NL)

3. **Separate Scripts by Member State**
   - When variations too complex
   - Example: `tax_calculator_de.py`, `tax_calculator_fr.py`

### Regulation vs Directive

**Regulations** (direct application):
- MiFID II, PRIIPS, SFDR, Taxonomy - same calculation across all member states
- Scripts can be EU-wide

**Directives** (transposition):
- IDD, Pensions Directive - member states transpose differently
- Scripts must handle variations

### Cross-Border Scenarios

**Pension totalisation**:
- Client worked in multiple member states
- EU Regulation 883/2004 coordination
- Pro-rata calculation required

**Tax treaties**:
- Double taxation avoidance
- Requires both member states' rules
- Script outputs which state has taxing rights

### Language and Currency

**Language**:
- Scripts output in English
- Regulatory references in original language + English
- Example: "BaFin Rundschreiben 4/2010 (WA) (BaFin Circular 4/2010 on Securities Trading)"

**Currency**:
- Scripts use EUR by default
- Support member state currencies (PLN, SEK, DKK, etc.)
- `--currency` parameter optional

### Product Governance

**Target Market Definition** (MiFID II/IDD):
- Scripts assess 6 dimensions: client type, knowledge, financial situation, risk tolerance, objectives, distribution strategy
- Output: Compatible, Neutral, Negative target market match

**PRIIPS KID Costs**:
- RIY (Reduction in Yield) must be calculated per EU methodology
- Scripts implement Delegated Regulation (EU) 2017/653 formulas exactly
- No room for variation

### Sustainability Disclosures (SFDR)

**Article 8 vs Article 9 funds**:
- Scripts calculate PAI (Principal Adverse Impacts)
- Taxonomy alignment calculation (environmental objectives)
- Support for Delegated Regulation (EU) 2022/1288

## Support

**Issues with scripts**:
1. Check the documentation in the script docstring
2. Review [Calculation Scripts Principle](../../CALCULATION_SCRIPTS_PRINCIPLE.md)
3. Check if member state is supported
4. Run tests to verify script is working correctly
5. File issue if genuine bug found

**Never**:
- Modify scripts without testing
- Bypass validation
- Skip verification step
- Trust LLM-generated calculation code
- Assume all member states work the same way

---

**Remember**: Financial calculations have zero tolerance for error. Always use validated scripts.
