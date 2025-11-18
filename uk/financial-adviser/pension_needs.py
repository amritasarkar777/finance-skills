#!/usr/bin/env python3
"""
UK Pension Needs Calculator

Calculates required pension pot at retirement using replacement ratio method,
integrated with State Pension and UK-specific considerations.

Key UK-specific features:
- State Pension integration (£221.20/week for 2024/25)
- Annual Allowance tracking (£60,000 standard, tapered for high earners)
- Lump Sum Allowance (£268,275 post-LTA abolition)
- Tax-free cash (typically 25% of pot)
- UK tax year (April 6 - April 5)

Usage:
    python pension_needs.py \\
        --current-income 50000 \\
        --age 45 \\
        --retirement-age 67 \\
        --output pension_analysis.json

Author: Financial Services Skills Project
Version: 1.0.0
Last Updated: 2025-01-18
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Dict, Any


class UKPensionCalculator:
    """Calculate UK pension needs with State Pension integration."""

    def __init__(self, tax_year: str = "2024/25"):
        """Initialize with current UK tax year limits."""
        self.tax_year = tax_year

        # 2024/25 Tax Year Limits (April 6, 2024 - April 5, 2025)
        self.limits = {
            "state_pension_weekly": 221.20,  # Full new State Pension
            "state_pension_annual": 221.20 * 52,  # £11,502.40
            "annual_allowance": 60000,
            "annual_allowance_min_tapered": 10000,  # Minimum after taper
            "taper_threshold_income": 200000,  # Threshold income
            "taper_adjusted_income": 260000,  # Adjusted income
            "lump_sum_allowance": 268275,  # Post-LTA abolition
            "lump_sum_death_benefit_allowance": 1073100,
            "personal_allowance": 12570,
            "basic_rate_band": 37700,  # England/Wales/NI
            "higher_rate_band": 125140,
        }

    def _validate_inputs(
        self,
        current_income: float,
        age: int,
        retirement_age: int,
        retirement_duration: int,
        replacement_ratio: float,
        inflation_rate: float,
        nominal_return: float,
        current_pension_pot: float,
        state_pension_years: int
    ) -> None:
        """Validate all inputs."""

        if current_income <= 0:
            raise ValueError("Current income must be positive")

        if age < 18 or age > 100:
            raise ValueError("Age must be between 18 and 100")

        if retirement_age < age:
            raise ValueError("Retirement age must be greater than current age")

        if retirement_age < 55:
            raise ValueError("Retirement age cannot be below 55 (minimum pension access age)")

        if retirement_age > 75:
            raise ValueError("Retirement age cannot exceed 75")

        if retirement_duration < 1 or retirement_duration > 50:
            raise ValueError("Retirement duration must be between 1 and 50 years")

        if replacement_ratio <= 0 or replacement_ratio > 1.5:
            raise ValueError("Replacement ratio must be between 0 and 1.5")

        if inflation_rate < 0 or inflation_rate > 0.15:
            raise ValueError("Inflation rate must be between 0 and 15%")

        if nominal_return < 0 or nominal_return > 0.20:
            raise ValueError("Nominal return must be between 0 and 20%")

        if current_pension_pot < 0:
            raise ValueError("Current pension pot cannot be negative")

        if state_pension_years < 0 or state_pension_years > 50:
            raise ValueError("State pension qualifying years must be between 0 and 50")

    def _estimate_state_pension(
        self,
        state_pension_years: int
    ) -> Dict[str, float]:
        """
        Estimate State Pension entitlement.

        New State Pension (post-April 2016):
        - Full amount: £221.20/week (35 qualifying years)
        - Pro-rated: (years / 35) × full amount
        - Minimum 10 years for any payment
        """

        full_annual = self.limits["state_pension_annual"]
        full_weekly = self.limits["state_pension_weekly"]

        if state_pension_years < 10:
            # Not enough qualifying years
            estimated_annual = 0
            estimated_weekly = 0
            note = "Less than 10 qualifying years - no State Pension entitlement"
        elif state_pension_years >= 35:
            # Full State Pension
            estimated_annual = full_annual
            estimated_weekly = full_weekly
            note = "Full State Pension (35+ qualifying years)"
        else:
            # Pro-rated
            estimated_annual = (state_pension_years / 35) * full_annual
            estimated_weekly = (state_pension_years / 35) * full_weekly
            note = f"Pro-rated State Pension ({state_pension_years}/35 years)"

        # Tax on State Pension (uses personal allowance)
        # State Pension is taxable but no tax deducted at source
        taxable_state_pension = max(0, estimated_annual - self.limits["personal_allowance"])

        # Assume basic rate tax (20%)
        if taxable_state_pension > 0:
            if taxable_state_pension <= self.limits["basic_rate_band"]:
                tax_on_state_pension = taxable_state_pension * 0.20
            else:
                basic_tax = self.limits["basic_rate_band"] * 0.20
                higher_tax = (taxable_state_pension - self.limits["basic_rate_band"]) * 0.40
                tax_on_state_pension = basic_tax + higher_tax
        else:
            tax_on_state_pension = 0

        after_tax_annual = estimated_annual - tax_on_state_pension

        return {
            "qualifying_years": state_pension_years,
            "estimated_weekly": round(estimated_weekly, 2),
            "estimated_annual_gross": round(estimated_annual, 2),
            "estimated_tax": round(tax_on_state_pension, 2),
            "estimated_annual_net": round(after_tax_annual, 2),
            "full_state_pension": round(full_annual, 2),
            "note": note
        }

    def _calculate_required_pension_pot(
        self,
        annual_income_needed: float,
        real_return: float,
        retirement_duration: int
    ) -> float:
        """
        Calculate required pension pot using annuity formula.

        PV = PMT × [(1 - (1+r)^-n) / r]
        """

        if abs(real_return) < 0.0001:
            # Edge case: zero real return
            return annual_income_needed * retirement_duration

        if real_return < 0:
            raise ValueError(
                f"Real return is negative ({real_return:.4f}). "
                "Pension pot would deplete. Cannot calculate."
            )

        pv_factor = (1 - (1 + real_return) ** -retirement_duration) / real_return
        required_pot = annual_income_needed * pv_factor

        return required_pot

    def _calculate_contributions_needed(
        self,
        required_pot: float,
        current_pot: float,
        years_to_retirement: int,
        nominal_return: float
    ) -> Dict[str, float]:
        """
        Calculate annual contributions needed to reach target.

        FV = PV(1+r)^n + PMT × [((1+r)^n - 1) / r]
        Solve for PMT.
        """

        if years_to_retirement == 0:
            shortfall = max(0, required_pot - current_pot)
            return {
                "shortfall": shortfall,
                "annual_contribution": shortfall,
                "monthly_contribution": shortfall / 12
            }

        # Future value of current pot
        fv_current_pot = current_pot * (1 + nominal_return) ** years_to_retirement

        # Shortfall
        shortfall = required_pot - fv_current_pot

        if shortfall <= 0:
            # Already on track
            return {
                "shortfall": 0,
                "annual_contribution": 0,
                "monthly_contribution": 0,
                "current_pot_future_value": round(fv_current_pot, 2),
                "on_track": True
            }

        # Calculate annual contribution needed
        if abs(nominal_return) < 0.0001:
            # Zero return edge case
            annual_contribution = shortfall / years_to_retirement
        else:
            annual_contribution = shortfall / (((1 + nominal_return) ** years_to_retirement - 1) / nominal_return)

        monthly_contribution = annual_contribution / 12

        return {
            "shortfall": round(shortfall, 2),
            "annual_contribution": round(annual_contribution, 2),
            "monthly_contribution": round(monthly_contribution, 2),
            "current_pot_future_value": round(fv_current_pot, 2),
            "on_track": False
        }

    def _check_annual_allowance(
        self,
        annual_contribution: float,
        current_income: float
    ) -> Dict[str, Any]:
        """
        Check if contributions exceed Annual Allowance.

        Standard AA: £60,000 (2024/25)
        Tapered AA: Reduces by £1 for every £2 over £260k adjusted income
        Minimum AA: £10,000
        """

        standard_aa = self.limits["annual_allowance"]

        # Simple taper calculation
        # Threshold income: £200k, Adjusted income: £260k
        if current_income > self.limits["taper_adjusted_income"]:
            excess = current_income - self.limits["taper_adjusted_income"]
            taper_reduction = excess / 2
            tapered_aa = max(
                self.limits["annual_allowance_min_tapered"],
                standard_aa - taper_reduction
            )
            applicable_aa = tapered_aa
            note = f"Tapered Annual Allowance applies (income over £{self.limits['taper_adjusted_income']:,.0f})"
        else:
            applicable_aa = standard_aa
            note = "Standard Annual Allowance applies"

        exceeds_aa = annual_contribution > applicable_aa

        if exceeds_aa:
            excess_amount = annual_contribution - applicable_aa
            warning = (
                f"Annual contribution of £{annual_contribution:,.0f} exceeds "
                f"Annual Allowance of £{applicable_aa:,.0f}. "
                f"Excess of £{excess_amount:,.0f} will incur tax charge at marginal rate."
            )
        else:
            excess_amount = 0
            warning = None

        return {
            "applicable_annual_allowance": round(applicable_aa, 2),
            "annual_contribution": round(annual_contribution, 2),
            "exceeds_allowance": exceeds_aa,
            "excess_amount": round(excess_amount, 2) if exceeds_aa else 0,
            "warning": warning,
            "note": note
        }

    def _verify_calculation(
        self,
        annual_income_needed: float,
        pension_pot_required: float,
        real_return: float,
        retirement_duration: int
    ) -> Dict[str, Any]:
        """
        Verify calculation using reverse calculation.

        Calculate income that the required pot would generate.
        Should match needed income within tolerance.
        """

        if abs(real_return) < 0.0001:
            generated_income = pension_pot_required / retirement_duration
        else:
            generated_income = pension_pot_required * real_return / (
                1 - (1 + real_return) ** -retirement_duration
            )

        difference = abs(generated_income - annual_income_needed)
        tolerance = annual_income_needed * 0.01  # 1%

        return {
            "income_needed": round(annual_income_needed, 2),
            "income_generated": round(generated_income, 2),
            "difference": round(difference, 2),
            "verification_passed": difference < tolerance
        }

    def calculate_pension_needs(
        self,
        current_income: float,
        age: int,
        retirement_age: int,
        retirement_duration: int = 30,
        replacement_ratio: float = 0.70,
        inflation_rate: float = 0.025,
        nominal_return: float = 0.05,
        current_pension_pot: float = 0,
        state_pension_years: int = 35
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive UK pension needs analysis.

        Returns dict with all calculations, verification, and warnings.
        """

        # Validate inputs
        self._validate_inputs(
            current_income, age, retirement_age, retirement_duration,
            replacement_ratio, inflation_rate, nominal_return,
            current_pension_pot, state_pension_years
        )

        years_to_retirement = retirement_age - age

        # Calculate real return
        real_return = ((1 + nominal_return) / (1 + inflation_rate)) - 1

        # Future income need (inflation-adjusted)
        future_income_need = current_income * replacement_ratio * (
            (1 + inflation_rate) ** years_to_retirement
        )

        # State Pension estimate
        state_pension = self._estimate_state_pension(state_pension_years)

        # Income needed from pension pot (after State Pension)
        pension_pot_income_needed = future_income_need - state_pension["estimated_annual_net"]
        pension_pot_income_needed = max(0, pension_pot_income_needed)

        # Required pension pot
        required_pot = self._calculate_required_pension_pot(
            pension_pot_income_needed,
            real_return,
            retirement_duration
        )

        # Contributions needed
        contributions = self._calculate_contributions_needed(
            required_pot,
            current_pension_pot,
            years_to_retirement,
            nominal_return
        )

        # Annual Allowance check
        aa_check = self._check_annual_allowance(
            contributions.get("annual_contribution", 0),
            current_income
        )

        # Verify calculation
        verification = self._verify_calculation(
            pension_pot_income_needed,
            required_pot,
            real_return,
            retirement_duration
        )

        # Tax-free cash estimate (25% of pot, capped at Lump Sum Allowance)
        tax_free_cash = min(
            required_pot * 0.25,
            self.limits["lump_sum_allowance"]
        )

        # Generate warnings
        warnings = self._generate_warnings(
            contributions.get("annual_contribution", 0),
            current_income,
            current_pension_pot,
            required_pot,
            state_pension_years,
            aa_check
        )

        # Compile results
        result = {
            "calculation_date": datetime.now().isoformat(),
            "tax_year": self.tax_year,
            "inputs": {
                "current_income": float(current_income),
                "age": age,
                "retirement_age": retirement_age,
                "years_to_retirement": years_to_retirement,
                "retirement_duration": retirement_duration,
                "replacement_ratio": replacement_ratio,
                "inflation_rate": inflation_rate,
                "nominal_return": nominal_return,
                "real_return": round(real_return, 4),
                "current_pension_pot": float(current_pension_pot),
                "state_pension_years": state_pension_years
            },
            "calculated_values": {
                "current_income": round(current_income, 2),
                "target_replacement_ratio": replacement_ratio,
                "future_income_need_gross": round(future_income_need, 2),
                "state_pension_net": round(state_pension["estimated_annual_net"], 2),
                "pension_pot_income_needed": round(pension_pot_income_needed, 2),
                "required_pension_pot": round(required_pot, 2),
                "current_pension_pot": round(current_pension_pot, 2),
                "shortfall": round(contributions.get("shortfall", 0), 2),
                "annual_contribution_needed": round(contributions.get("annual_contribution", 0), 2),
                "monthly_contribution_needed": round(contributions.get("monthly_contribution", 0), 2),
                "contribution_as_percentage_of_income": round(
                    (contributions.get("annual_contribution", 0) / current_income * 100), 2
                ) if current_income > 0 else 0
            },
            "state_pension_analysis": state_pension,
            "annual_allowance_check": aa_check,
            "tax_free_cash_estimate": {
                "estimated_amount": round(tax_free_cash, 2),
                "percentage_of_pot": 25.0 if tax_free_cash < required_pot * 0.25 else round((tax_free_cash / required_pot * 100), 2),
                "lump_sum_allowance": self.limits["lump_sum_allowance"],
                "note": "25% of pension pot, capped at Lump Sum Allowance (£268,275)"
            },
            "verification": verification,
            "warnings": warnings
        }

        return result

    def _generate_warnings(
        self,
        annual_contribution: float,
        current_income: float,
        current_pot: float,
        required_pot: float,
        state_pension_years: int,
        aa_check: Dict[str, Any]
    ) -> list:
        """Generate warnings based on analysis."""

        warnings = []

        # High contribution rate
        if current_income > 0:
            contribution_rate = annual_contribution / current_income
            if contribution_rate > 0.30:
                warnings.append(
                    f"Very high contribution rate ({contribution_rate*100:.1f}% of income). "
                    "Consider reducing replacement ratio or increasing retirement age."
                )

        # Annual Allowance exceeded
        if aa_check.get("warning"):
            warnings.append(aa_check["warning"])

        # Low State Pension years
        if state_pension_years < 35:
            warnings.append(
                f"Only {state_pension_years} State Pension qualifying years. "
                f"Consider making voluntary NI contributions to reach 35 years for full State Pension."
            )

        # Very low current pot
        if current_pot == 0 and current_income > 20000:
            warnings.append(
                "No existing pension pot. Start contributing now to benefit from compound growth and tax relief."
            )

        # Large gap
        if current_pot > 0 and required_pot > 0:
            gap_percentage = (required_pot - current_pot) / required_pot
            if gap_percentage > 0.80:
                warnings.append(
                    f"Current pension pot is only {(1-gap_percentage)*100:.0f}% of target. "
                    "Significant catch-up contributions needed."
                )

        return warnings


def main():
    """Command-line interface for UK pension calculator."""

    parser = argparse.ArgumentParser(
        description="Calculate UK pension needs with State Pension integration"
    )

    # Required inputs
    parser.add_argument("--current-income", type=float, required=True,
                       help="Current annual gross income (£)")
    parser.add_argument("--age", type=int, required=True,
                       help="Current age")
    parser.add_argument("--retirement-age", type=int, required=True,
                       help="Planned retirement age")

    # Optional inputs
    parser.add_argument("--retirement-duration", type=int, default=30,
                       help="Years in retirement (default: 30)")
    parser.add_argument("--replacement-ratio", type=float, default=0.70,
                       help="Target income replacement ratio (default: 0.70 = 70%%)")
    parser.add_argument("--inflation-rate", type=float, default=0.025,
                       help="Expected inflation rate (default: 0.025 = 2.5%%)")
    parser.add_argument("--nominal-return", type=float, default=0.05,
                       help="Expected investment return (default: 0.05 = 5%%)")
    parser.add_argument("--current-pension-pot", type=float, default=0,
                       help="Current pension pot value (£)")
    parser.add_argument("--state-pension-years", type=int, default=35,
                       help="State Pension qualifying years (default: 35)")

    # Output
    parser.add_argument("--output", type=str, default="pension_analysis.json",
                       help="Output JSON file path")

    args = parser.parse_args()

    # Create calculator
    calc = UKPensionCalculator()

    try:
        # Calculate
        result = calc.calculate_pension_needs(
            current_income=args.current_income,
            age=args.age,
            retirement_age=args.retirement_age,
            retirement_duration=args.retirement_duration,
            replacement_ratio=args.replacement_ratio,
            inflation_rate=args.inflation_rate,
            nominal_return=args.nominal_return,
            current_pension_pot=args.current_pension_pot,
            state_pension_years=args.state_pension_years
        )

        # Write output
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)

        print(f"UK pension needs analysis complete. Results written to {args.output}")
        print(f"\nSummary:")
        print(f"  Required Pension Pot: £{result['calculated_values']['required_pension_pot']:,.0f}")
        print(f"  Current Pension Pot: £{result['calculated_values']['current_pension_pot']:,.0f}")
        print(f"  Annual Contribution Needed: £{result['calculated_values']['annual_contribution_needed']:,.0f}")
        print(f"  Monthly Contribution Needed: £{result['calculated_values']['monthly_contribution_needed']:,.0f}")
        print(f"  State Pension (net): £{result['state_pension_analysis']['estimated_annual_net']:,.0f}/year")
        print(f"\nVerification: {'✓ PASSED' if result['verification']['verification_passed'] else '✗ FAILED'}")

        if result['warnings']:
            print(f"\n⚠ Warnings: {len(result['warnings'])}")
            for warning in result['warnings']:
                print(f"  - {warning}")

        return 0

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
