# Financial Calculations: NEVER Trust the LLM

**CRITICAL PRINCIPLE**: Financial calculations must ALWAYS be performed by validated scripts, never by the LLM generating code or calculating directly.

## Why This Matters

**LLMs can make calculation errors**:
- Rounding errors in multi-step calculations
- Incorrect formula application
- Edge case handling failures
- Inconsistent precision
- Silent failures that produce plausible-looking but wrong results

**Financial calculations have zero tolerance for error**:
- Client advice based on wrong calculations can cause financial harm
- Regulatory compliance requires accurate calculations
- Retirement/tax planning errors compound over decades
- Fiduciary duty requires utmost care and accuracy

**Example of potential LLM error**:
```
User: "Calculate retirement needs for $100k income, 25 years to retirement, 0.06 return"

LLM might calculate:
- Forget to adjust for inflation
- Use wrong formula for annuity present value
- Round incorrectly in intermediate steps
- Miss edge case (e.g., zero real return)
- Provide answer that looks reasonable but is wrong by $200,000
```

**This is unacceptable in financial services.**

## The Correct Approach

### DO: Provide Validated Calculation Scripts

**Every Skill involving calculations must include**:

1. **Production-ready scripts** in the skill directory
2. **Input validation** (reject invalid parameters)
3. **Self-verification** (cross-check using alternative method)
4. **Verbose output** (show all steps, not just final answer)
5. **Edge case handling** (zero returns, division by zero, etc.)
6. **Current year limits** (2025 IRA limits, tax brackets, etc.)
7. **Clear documentation** (what it calculates, assumptions, limitations)

### DON'T: Ask LLM to Calculate or Generate Calculation Code

**NEVER do this in Skills**:

```markdown
❌ BAD: Calculate the required retirement savings:

1. Determine future income need: current_income × replacement_ratio × (1 + inflation)^years
2. Calculate required portfolio: Use 4% rule
3. Calculate annual savings: Divide by years to retirement

Claude will perform these calculations for you.
```

**Why this is bad**:
- LLM might miscalculate at any step
- No verification mechanism
- No validation of inputs
- No handling of edge cases
- Results not reproducible
- Cannot be audited

**ALWAYS do this instead**:

```markdown
✅ GOOD: Calculate the required retirement savings:

```bash
python scripts/retirement_needs.py \
  --current-income 150000 \
  --age 45 \
  --retirement-age 67 \
  --output analysis.json
```

This script:
- Validates all inputs
- Handles edge cases (zero real return, etc.)
- Self-verifies using alternative calculation method
- Outputs detailed breakdown with all assumptions
- Produces reproducible results

Review output file `analysis.json` for complete analysis.
```

## What Calculations Require Scripts

### High-Risk Calculations (ALWAYS script)

**Retirement Planning**:
- Retirement needs analysis (replacement ratio method)
- Monte Carlo retirement simulations
- Safe withdrawal rate calculations
- Social Security optimization
- Pension vs lump sum comparisons

**Tax Planning**:
- Tax bracket projections
- Roth conversion analysis (including IRMAA cliffs)
- Required Minimum Distribution (RMD) calculations
- Tax-loss harvesting optimization
- Estate tax calculations

**Insurance Planning**:
- Life insurance needs analysis
- Disability income replacement calculations
- Long-term care cost projections

**Investment Planning**:
- Asset allocation optimization
- Rebalancing calculations
- Cost basis tracking
- Performance attribution

**Regulatory Compliance**:
- Form ADV AUM calculations (regulatory assets)
- FINRA net capital calculations
- Suitability score calculations

### Medium-Risk Calculations (Script recommended)

**Financial Planning**:
- Emergency fund adequacy
- Debt payoff schedules
- Education funding (529 projections)
- Cash flow analysis

**Investment Analysis**:
- IRR (Internal Rate of Return)
- NPV (Net Present Value)
- Sharpe ratio, Sortino ratio
- Alpha, beta calculations

### Low-Risk Calculations (LLM acceptable)

**Simple one-step calculations**:
- Percentage of total: 10% of $100,000 = $10,000
- Simple interest: $10,000 × 5% = $500
- Basic ratios: $100,000 / $50,000 = 2.0

**Even for these, consider scripts if**:
- Used frequently (save tokens, increase speed)
- Part of larger workflow (consistency)
- Require validation (e.g., checking AUM is within $10M for Form ADV brackets)

## Script Design Principles

### 1. Input Validation

**ALWAYS validate before calculating**:

```python
def validate_inputs(current_income, age, retirement_age, replacement_ratio):
    """Validate all inputs, raise ValueError if invalid."""

    if current_income <= 0:
        raise ValueError("Current income must be positive")

    if age < 18 or age > 100:
        raise ValueError("Age must be between 18 and 100")

    if retirement_age <= age:
        raise ValueError("Retirement age must be greater than current age")

    if replacement_ratio <= 0 or replacement_ratio > 2.0:
        raise ValueError("Replacement ratio must be between 0 and 2.0")

    # Continue for all parameters...
```

**Why this matters**: Invalid inputs produce nonsense outputs. Validation catches errors before they propagate.

### 2. Edge Case Handling

**ALWAYS handle edge cases explicitly**:

```python
def calculate_portfolio_value(income_needed, real_return, duration):
    """Calculate required portfolio using annuity formula."""

    # Edge case: zero or near-zero real return
    if abs(real_return) < 0.0001:
        # Simple multiplication (no compounding)
        return income_needed * duration

    # Edge case: negative real return
    if real_return < 0:
        raise ValueError(
            f"Real return is negative ({real_return:.4f}). "
            "Portfolio would deplete. Cannot calculate required value."
        )

    # Standard case: positive real return
    pv_factor = (1 - (1 + real_return) ** -duration) / real_return
    return income_needed * pv_factor
```

**Common edge cases in financial calculations**:
- Zero returns (no compounding)
- Negative returns (portfolio depletion)
- Division by zero
- Very large numbers (overflow)
- Very small numbers (underflow)
- Infinite values

### 3. Self-Verification

**ALWAYS verify calculations using alternative method**:

```python
def verify_calculation(income_needed, portfolio_value, real_return, duration):
    """
    Verify calculation using reverse calculation.

    We calculated portfolio_value needed to generate income_needed.
    Verify: Calculate income that portfolio_value would generate.
    Should match income_needed within tolerance.
    """

    if abs(real_return) < 0.0001:
        generated_income = portfolio_value / duration
    else:
        # Annuity payment formula (reverse of PV calculation)
        generated_income = portfolio_value * real_return / (
            1 - (1 + real_return) ** -duration
        )

    difference = abs(generated_income - income_needed)
    tolerance = income_needed * 0.01  # 1% tolerance

    return {
        "income_needed": income_needed,
        "income_generated": generated_income,
        "difference": difference,
        "passed": difference < tolerance
    }
```

**Verification strategies**:
- Reverse calculation (calculate input from output)
- Alternative formula (different method, same result)
- Known test cases (verify against hand-calculated examples)
- Boundary checks (does $0 input produce $0 output?)

### 4. Verbose Output

**ALWAYS show calculation steps, not just final answer**:

```python
result = {
    "inputs": {
        "current_income": 150000,
        "replacement_ratio": 0.80,
        "inflation_rate": 0.025,
        "years_to_retirement": 20
    },
    "intermediate_calculations": {
        "future_income_need": 245960.27,
        "social_security_estimate": 48000.00,
        "portfolio_income_needed": 197960.27,
        "real_return": 0.0341,  # (1.06 / 1.025) - 1
        "pv_factor": 23.456
    },
    "final_results": {
        "required_portfolio_value": 4643522.00,
        "annual_savings_required": 126543.00,
        "monthly_savings_required": 10545.25
    },
    "verification": {
        "calculation_verified": True,
        "difference": 12.45  # Within tolerance
    }
}
```

**Why verbose output matters**:
- Auditable (can trace every step)
- Debuggable (can spot errors in intermediate steps)
- Explainable to clients (show your work)
- Verifiable (compliance can review)

### 5. Current Year Limits

**ALWAYS use centralized limits file updated annually**:

```python
class RetirementCalculator:
    def __init__(self, limits_file="limits_2025.json"):
        """Load current year limits from file."""

        with open(limits_file) as f:
            self.limits = json.load(f)

        # Validate limits file has required fields
        required = [
            "ira_contribution_limit",
            "roth_income_phaseout_single",
            "social_security_max_benefit",
            "rmd_age"
        ]

        for field in required:
            if field not in self.limits:
                raise ValueError(f"Limits file missing required field: {field}")
```

**limits_2025.json**:
```json
{
  "ira_contribution_limit": 7000,
  "ira_catch_up_limit": 1000,
  "roth_income_phaseout_single_start": 150000,
  "roth_income_phaseout_single_end": 165000,
  "social_security_max_benefit_fra": 48216,
  "social_security_wage_base": 176100,
  "rmd_age": 73,
  "tax_brackets_single": [
    [11925, 0.10],
    [48475, 0.12],
    [103350, 0.22]
  ]
}
```

**Update process**:
1. IRS announces new limits (typically November)
2. Update limits_2025.json → limits_2026.json
3. Update scripts to reference limits_2026.json
4. Test with new limits
5. Deploy updated scripts

### 6. Documentation

**ALWAYS document scripts thoroughly**:

```python
"""
Retirement Needs Calculator - US Edition

Calculates required retirement savings using replacement ratio method.

Formulas Used:
- Future income need: current_income × replacement_ratio × (1 + inflation)^years
- Required portfolio: income_needed × [(1 - (1+r)^-n) / r]
  where r = real return, n = retirement duration
- Annual savings: future_value × [r / ((1+r)^n - 1)]

Assumptions:
- Constant inflation rate (default 2.5%)
- Constant investment returns (default 6%)
- Level real income need throughout retirement
- Social Security starts at retirement age (not optimized)
- Tax rates remain constant (uses current brackets)

Limitations:
- Does not account for sequence of returns risk
- Simplified Social Security calculation (not full PIA formula)
- Does not consider state taxes
- Does not model variable spending in retirement
- No monte carlo simulation (deterministic only)

For more sophisticated analysis, use:
- Monte Carlo simulator (retirement_monte_carlo.py)
- Social Security optimizer (ss_optimizer.py)
- Tax planning tool (tax_optimizer.py)

Usage:
    python retirement_needs.py --current-income 150000 --age 45 --retirement-age 67

Author: Financial Services Skills Project
Version: 2.0.0
Last Updated: 2025-01-01
"""
```

## Skill Instruction Pattern

**In SKILL.md, use this pattern**:

```markdown
## Retirement Needs Analysis

**IMPORTANT**: Do NOT calculate retirement needs yourself. ALWAYS use the validated script.

**Run the calculation**:

```bash
python scripts/retirement_needs.py \
  --current-income [income] \
  --age [current_age] \
  --retirement-age [retirement_age] \
  --replacement-ratio [ratio] \
  --output retirement_analysis.json
```

**Review the output**:

The script produces `retirement_analysis.json` with:
- Required portfolio value
- Annual/monthly savings needed
- Social Security estimate
- IRMAA analysis
- RMD projections
- Self-verification results

**Explain to client**:

Use the values from the JSON output file to explain:
1. Future income need (inflation-adjusted)
2. Social Security estimate and after-tax amount
3. Portfolio income requirement
4. Required savings (monthly and annual)
5. Key assumptions (return, inflation, tax treatment)
6. Warnings (high savings rate, short timeline, IRMAA triggers)

**DO NOT**:
- ❌ Generate your own calculation code
- ❌ Calculate values directly
- ❌ Modify the script without testing and verification
- ❌ Skip verification step
- ❌ Present results without showing assumptions
```

## Script Inventory

### US Calculations

**Retirement Planning** (`us/scripts/`):
- `retirement_needs.py` - Retirement needs analysis (replacement ratio method)
- `roth_conversion.py` - Roth conversion analysis with IRMAA
- `social_security_optimizer.py` - SS claiming strategy optimization
- `rmd_calculator.py` - Required minimum distributions
- `safe_withdrawal_rate.py` - SWR with monte carlo

**Tax Planning** (`us/scripts/`):
- `tax_bracket_projector.py` - Multi-year tax projection
- `irmaa_calculator.py` - Medicare IRMAA cliff analysis
- `estate_tax_calculator.py` - Estate tax with portability

**Compliance** (`us/scripts/`):
- `form_adv_aum.py` - Regulatory AUM calculation
- `adv_filing_deadline.py` - Form ADV deadline calculator

### UK Calculations

**Retirement Planning** (`uk/scripts/`):
- `pension_needs.py` - Pension needs with state pension
- `lifetime_allowance.py` - LTA calculations (historical, pre-2024)
- `annual_allowance.py` - AA including taper
- `drawdown_calculator.py` - Pension drawdown planning

**Tax Planning** (`uk/scripts/`):
- `income_tax.py` - Income tax (England/Wales/Scotland/NI)
- `capital_gains.py` - CGT with annual exempt amount
- `inheritance_tax.py` - IHT with RNRB

### EU Calculations

**Retirement Planning** (`eu/scripts/`):
- `pension_totalisation.py` - Cross-border pension calculation (Reg 883/2004)
- `pepp_calculator.py` - PEPP projections

**Product Governance** (`eu/scripts/`):
- `target_market_match.py` - Client vs target market matching
- `pri ips_kid_costs.py` - PRIIPS cost calculations (RIY, total costs)

## Testing Calculation Scripts

**Every calculation script must have tests**:

```python
# test_retirement_needs.py

import unittest
from retirement_needs import RetirementCalculator

class TestRetirementCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = RetirementCalculator()

    def test_basic_calculation(self):
        """Test basic retirement needs calculation."""
        result = self.calc.calculate_retirement_needs(
            current_income=100000,
            current_age=40,
            retirement_age=65,
            retirement_duration=25,
            replacement_ratio=0.80,
            inflation_rate=0.025,
            nominal_return=0.06
        )

        # Should produce positive, reasonable values
        self.assertGreater(result['calculated_values']['required_portfolio_value'], 0)
        self.assertLess(result['calculated_values']['required_portfolio_value'], 10000000)

        # Verification should pass
        self.assertTrue(result['verification']['verification_passed'])

    def test_zero_real_return_edge_case(self):
        """Test edge case: inflation equals return (zero real return)."""
        result = self.calc.calculate_retirement_needs(
            current_income=100000,
            current_age=40,
            retirement_age=65,
            inflation_rate=0.03,
            nominal_return=0.03  # Same as inflation
        )

        # Should handle without error
        self.assertIsNotNone(result)
        # Should still verify
        self.assertTrue(result['verification']['verification_passed'])

    def test_invalid_inputs(self):
        """Test that invalid inputs raise errors."""

        with self.assertRaises(ValueError):
            # Negative income
            self.calc.calculate_retirement_needs(
                current_income=-1000,
                current_age=40,
                retirement_age=65
            )

        with self.assertRaises(ValueError):
            # Retirement age before current age
            self.calc.calculate_retirement_needs(
                current_income=100000,
                current_age=65,
                retirement_age=40
            )

    def test_high_income_irmaa(self):
        """Test IRMAA triggers for high income retirees."""
        result = self.calc.calculate_retirement_needs(
            current_income=300000,
            current_age=50,
            retirement_age=67
        )

        # Should identify IRMAA impact
        irmaa = result['irmaa_analysis']
        self.assertGreater(irmaa['current_irmaa_surcharge_monthly'], 0)
        self.assertIsNotNone(irmaa['warning'])

if __name__ == '__main__':
    unittest.main()
```

**Run tests before deployment**:
```bash
python -m unittest test_retirement_needs.py
```

## Summary: The Golden Rule

**NEVER TRUST THE LLM FOR FINANCIAL CALCULATIONS**

Instead:

1. ✅ Provide validated, tested calculation scripts
2. ✅ Include input validation and edge case handling
3. ✅ Self-verify using alternative calculation method
4. ✅ Output verbose results showing all steps
5. ✅ Use current year limits from centralized files
6. ✅ Document formulas, assumptions, and limitations
7. ✅ Test thoroughly with unit tests and edge cases
8. ✅ Instruct Claude to ALWAYS use scripts, NEVER calculate directly

**The LLM's role**: Explain results, interpret for clients, provide context and guidance

**The script's role**: Perform all calculations with perfect accuracy

**This protects clients, ensures regulatory compliance, and maintains fiduciary duty.**

---

**See also**:
- [Main Financial Services Skills Authoring Guide](./FINANCIAL_SERVICES_SKILL_AUTHORING.md)
- [US Calculation Scripts](./us/scripts/)
- [UK Calculation Scripts](./uk/scripts/)
- [EU Calculation Scripts](./eu/scripts/)
