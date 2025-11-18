# US Financial Calculation Scripts

**⚠️ CRITICAL**: NEVER trust the LLM for financial calculations. ALWAYS use these validated scripts.

## Why Scripts Are Required

LLMs can make subtle calculation errors that produce plausible-looking but incorrect results. In financial services, this is unacceptable because:

- Client advice based on wrong calculations causes financial harm
- Regulatory compliance requires accurate, auditable calculations
- Fiduciary duty requires utmost care and accuracy
- Errors compound over decades in retirement/tax planning

See [../../CALCULATION_SCRIPTS_PRINCIPLE.md](../../CALCULATION_SCRIPTS_PRINCIPLE.md) for complete explanation.

## Available Scripts

### Retirement Planning

**`retirement_needs.py`** - Comprehensive retirement needs analysis
- Calculates required portfolio value using replacement ratio method
- Integrates Social Security estimation
- Analyzes IRMAA impact (Medicare surcharges)
- Calculates RMD (Required Minimum Distribution) projections
- Self-verifies using alternative calculation method
- Handles edge cases (zero real return, negative returns, etc.)

**Usage**:
```bash
python retirement_needs.py \
  --current-income 150000 \
  --age 45 \
  --retirement-age 67 \
  --replacement-ratio 0.80 \
  --output analysis.json
```

**Output**: JSON file with detailed analysis and verification results

**Status**: ✅ Production ready (2025 limits current)

### Tax Planning

**`roth_conversion.py`** - Roth conversion analysis (COMING SOON)
- Tax cost of conversion
- Break-even analysis
- IRMAA cliff detection
- Multi-year conversion strategies

**`tax_bracket_projector.py`** - Multi-year tax projection (COMING SOON)
- Projects future tax liability
- Considers RMDs, Social Security taxation
- Marginal vs effective rate analysis

**`irmaa_calculator.py`** - Medicare IRMAA cliff analysis (COMING SOON)
- Identifies IRMAA thresholds
- Shows surcharge costs
- Recommends income management strategies

### Social Security

**`social_security_optimizer.py`** - SS claiming optimization (COMING SOON)
- Compares claiming ages (62, FRA, 70)
- Spousal benefit analysis
- Survivor benefit analysis
- Break-even calculations

### Required Minimum Distributions

**`rmd_calculator.py`** - RMD calculations (COMING SOON)
- Uses IRS Uniform Lifetime Table
- Calculates annual RMDs
- Projects RMD schedule
- QCD (Qualified Charitable Distribution) planning

### Estate Planning

**`estate_tax_calculator.py`** - Estate tax (COMING SOON)
- Current exemption ($13.99M for 2025)
- Portability (DSUE) calculations
- 2026 sunset analysis (drops to ~$7M)

### Life Insurance

**`life_insurance_needs.py`** - Life insurance needs analysis (COMING SOON)
- Needs-based method
- Human Life Value method
- DIME method (Debt, Income, Mortgage, Education)

### Compliance

**`form_adv_aum.py`** - Form ADV regulatory AUM (COMING SOON)
- Calculates regulatory AUM per SEC rules
- Validates reporting brackets

**`adv_filing_deadline.py`** - Form ADV deadlines (COMING SOON)
- Calculates 90-day deadline from fiscal year-end
- Accounts for weekends/holidays

## Script Design Standards

All scripts in this directory follow these standards:

### 1. Input Validation
Every script validates inputs and raises `ValueError` for invalid parameters:
- Negative values where inappropriate
- Out-of-range values (age, rates, etc.)
- Logical inconsistencies (retirement age before current age)

### 2. Edge Case Handling
Explicit handling of edge cases:
- Zero returns (no compounding)
- Negative returns (portfolio depletion)
- Division by zero
- Boundary conditions

### 3. Self-Verification
Alternative calculation method to verify results:
- Reverse calculations
- Cross-checks with known formulas
- Tolerance checking (typically 1% or 0.01%)

### 4. Verbose Output
JSON output includes:
- All inputs
- Intermediate calculations
- Final results
- Verification results
- Warnings and alerts

### 5. Current Year Limits
Uses current IRS/SSA limits (2025):
- IRA contribution limits ($7,000 + $1,000 catch-up)
- 401(k) limits ($23,500 + $7,500/$11,250 catch-up)
- Tax brackets
- Social Security max benefit
- RMD age (73, rising to 75 in 2033)
- IRMAA thresholds
- Estate tax exemption ($13.99M)

**Update annually** when IRS releases Revenue Procedure (typically November).

### 6. Documentation
Every script includes:
- Detailed docstring explaining what it calculates
- Formulas used
- Assumptions made
- Limitations
- Usage examples

### 7. Testing
Every script has corresponding test file:
- `test_retirement_needs.py`
- Tests basic cases, edge cases, invalid inputs
- Verifies calculation accuracy
- Run with: `python -m unittest test_[script_name].py`

## How to Use in Skills

**In SKILL.md, ALWAYS follow this pattern**:

```markdown
## Retirement Needs Analysis

**IMPORTANT**: Do NOT calculate retirement needs yourself. ALWAYS use the script.

**Run the calculation**:

```bash
python scripts/retirement_needs.py \
  --current-income [amount] \
  --age [current_age] \
  --retirement-age [retirement_age] \
  --output retirement_analysis.json
```

**Review the output**:

The script produces detailed analysis including:
- Required portfolio value
- Annual/monthly savings needed
- Social Security estimate
- IRMAA analysis
- Verification results

Only proceed if `verification.verification_passed` is `true`.

**Explain to client**:

Use values from JSON output to explain:
- [Explain future income need]
- [Explain required savings]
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
python -m unittest test_retirement_needs.py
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
2. Include comprehensive docstring
3. Validate all inputs
4. Handle edge cases explicitly
5. Self-verify calculations
6. Output verbose JSON results
7. Create corresponding test file
8. Test thoroughly before deployment
9. Update this README

**Before committing**:
- Run all tests: `python -m unittest discover`
- Verify all tests pass
- Check that verification passes in output
- Test edge cases manually

## Maintenance

**Annual updates required**:

1. **November/December**: IRS releases Revenue Procedure with next year's limits
2. **Update scripts**: Modify 2025 limits to 2026 limits
3. **Test**: Run all tests with new limits
4. **Verify**: Manually check key calculations
5. **Deploy**: Update production scripts

**Monthly checks**:
- SSA announces COLA adjustments (usually October)
- Check for regulatory changes (SECURE Act updates, etc.)
- Review for any formula changes

## Support

**Issues with scripts**:
1. Check the documentation in the script docstring
2. Review [Calculation Scripts Principle](../../CALCULATION_SCRIPTS_PRINCIPLE.md)
3. Run tests to verify script is working correctly
4. File issue if genuine bug found

**Never**:
- Modify scripts without testing
- Bypass validation
- Skip verification step
- Trust LLM-generated calculation code

---

**Remember**: Financial calculations have zero tolerance for error. Always use validated scripts.
