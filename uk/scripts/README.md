# UK Financial Calculation Scripts

**⚠️ CRITICAL**: NEVER trust the LLM for financial calculations. ALWAYS use these validated scripts.

## Why Scripts Are Required

LLMs can make subtle calculation errors that produce plausible-looking but incorrect results. In financial services, this is unacceptable because:

- Client advice based on wrong calculations causes financial harm
- Regulatory compliance requires accurate, auditable calculations
- FCA Consumer Duty requires utmost care and accuracy
- Errors compound over decades in pension/tax planning

See [../../CALCULATION_SCRIPTS_PRINCIPLE.md](../../CALCULATION_SCRIPTS_PRINCIPLE.md) for complete explanation.

## Available Scripts

### Pension Planning

**`pension_needs.py`** - ✅ Comprehensive pension needs analysis
- Calculates required pension pot using replacement ratio method
- Integrates State Pension estimation
- Analyzes Annual Allowance usage and taper
- Calculates Lump Sum Allowance impact
- Self-verifies using alternative calculation method
- Handles edge cases (zero real return, negative returns, etc.)

**Usage**:
```bash
python pension_needs.py \
  --current-income 75000 \
  --age 45 \
  --retirement-age 67 \
  --replacement-ratio 0.70 \
  --output analysis.json
```

**Output**: JSON file with detailed analysis and verification results

### Tax Planning

**`income_tax_calculator.py`** - ✅ UK income tax calculation
- Supports England/Wales, Scotland, Northern Ireland tax bands
- Calculates income tax on salary, dividends, savings
- Personal allowance taper (over £100k)
- Marriage allowance
- High Income Child Benefit Charge

**`capital_gains_calculator.py`** - CGT calculation (COMING SOON)
- Annual exempt amount
- Basic/higher rate bands
- Residential property higher rates
- Business Asset Disposal Relief
- Investors' Relief

**`inheritance_tax_calculator.py`** - IHT calculation (COMING SOON)
- Nil-rate band (£325,000)
- Residence nil-rate band (£175,000)
- Taper rules
- Gifts and 7-year rule
- Business/agricultural relief

### Pension Allowances

**`annual_allowance_calculator.py`** - ✅ Annual Allowance
- Standard AA (£60,000 for 2024/25)
- Tapered AA (high earners)
- Carry forward rules (3 previous years)
- Money Purchase Annual Allowance (£10,000)

**`lump_sum_calculator.py`** - ✅ Lump sum calculations
- Lump Sum Allowance (£268,275 for 2024/25)
- Lump Sum and Death Benefit Allowance (£1,073,100)
- Tax-free cash calculations
- UFPLS (Uncrystallised Funds Pension Lump Sum)

### Pension Drawdown

**`drawdown_calculator.py`** - Drawdown planning (COMING SOON)
- Sustainable withdrawal rates
- Tax-efficient withdrawal strategies
- State Pension integration
- Emergency tax calculations
- Sequence of returns risk

### National Insurance

**`ni_calculator.py`** - National Insurance (COMING SOON)
- Class 1 (employed)
- Class 2 (self-employed)
- Class 4 (self-employed profits)
- Employment Allowance
- NI credits for State Pension

### Investment Accounts

**`isa_allowance_tracker.py`** - ISA allowance tracking (COMING SOON)
- Cash ISA
- Stocks & Shares ISA
- Lifetime ISA (£4,000 limit, 25% bonus)
- Junior ISA
- Subscription limits and timing

### Protection Planning

**`life_insurance_needs.py`** - ✅ Life insurance needs analysis
- Human Life Value (HLV) calculation
- Needs-based analysis (UK DIME-F method)
- Income multiplier method
- Mortgage protection requirements
- Family Income Benefit vs lump sum comparison
- Net needs after existing coverage

**`income_protection_needs.py`** - Income protection (COMING SOON)
- Income replacement calculation
- Deferred period analysis
- Benefit period recommendations
- Own occupation vs any occupation

**`critical_illness_calculator.py`** - Critical illness cover (COMING SOON)
- CI cover needs assessment
- Income protection during illness
- Debt coverage during incapacity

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

### 5. Current Tax Year Limits
Uses current HMRC/DWP limits (2024/25 tax year: April 6, 2024 - April 5, 2025):
- Personal Allowance (£12,570)
- Annual Allowance (£60,000)
- Lump Sum Allowance (£268,275)
- ISA allowance (£20,000)
- State Pension (£221.20/week)
- Income tax bands (England/Wales, Scotland, Northern Ireland)
- CGT annual exempt amount (£3,000)
- IHT nil-rate band (£325,000) and RNRB (£175,000)

**Update annually** when HMRC/DWP release new limits (typically announced in March Budget, effective April 6).

### 6. Documentation
Every script includes:
- Detailed docstring explaining what it calculates
- Formulas used
- Assumptions made
- Limitations
- Usage examples

### 7. Testing
Every script has corresponding test file:
- `test_pension_needs.py`
- Tests basic cases, edge cases, invalid inputs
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

Use values from JSON output to explain:
- [Explain future income need]
- [Explain required contributions]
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

1. **March**: Chancellor's Spring Budget announces new tax year limits
2. **April 6**: New tax year begins - update scripts with new limits
3. **Test**: Run all tests with new limits
4. **Verify**: Manually check key calculations
5. **Deploy**: Update production scripts

**Quarterly checks**:
- FCA regulatory updates
- DWP State Pension announcements
- HMRC guidance changes
- Review for any formula changes

## UK-Specific Considerations

### Tax Year vs Calendar Year
UK tax year runs April 6 - April 5. Always use tax year for:
- Income tax calculations
- Pension allowances
- ISA allowances
- CGT annual exempt amount

### Regional Variations
**Income Tax**: England/Wales, Scotland, and Northern Ireland have different tax bands:
- **Scotland**: 6 bands (starter, basic, intermediate, higher, advanced, top)
- **Wales**: Uses same bands as England (currently)
- **Northern Ireland**: Uses same bands as England

Always specify which region when calculating income tax.

### State Pension
State Pension calculation is complex:
- New State Pension (post-April 2016): £221.20/week (2024/25)
- Old State Pension (pre-April 2016): More complex with Basic + Additional
- Requires 35 qualifying years for full amount
- Scripts should use simplified estimation unless full NI record available

### Consumer Duty Implications
FCA Consumer Duty requires:
- Clear explanation of calculations
- Fair and accurate calculations
- Consideration of vulnerable customers
- Good outcomes focus

Scripts must produce output that supports Consumer Duty compliance.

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
