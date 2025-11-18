#!/usr/bin/env python3
"""
UK Income Tax Calculator - 2024/25 Tax Year

Calculates UK income tax with support for regional variations:
- England, Wales, Northern Ireland (same bands)
- Scotland (6 different bands)

Handles:
- Employment income, self-employment, pensions
- Savings income (Personal Savings Allowance)
- Dividend income (Dividend Allowance)
- Personal Allowance taper (£100k+ income)
- Marriage Allowance transfer
- High Income Child Benefit Charge

Tax Year: 6 April 2024 - 5 April 2025

Usage:
    python income_tax_calculator.py \\
        --employment-income 50000 \\
        --region england \\
        --output tax_calculation.json

Author: Financial Services Skills Project
Version: 1.0.0
Last Updated: 2025-01-18
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Dict, Any, List, Tuple


class UKIncomeTaxCalculator:
    """Calculate UK income tax for 2024/25 tax year."""

    def __init__(self, tax_year: str = "2024/25"):
        """Initialize with 2024/25 tax year rates and allowances."""
        self.tax_year = tax_year

        # Personal Allowance (tapering applies over £100k)
        self.personal_allowance_full = 12570
        self.personal_allowance_taper_threshold = 100000
        self.personal_allowance_taper_rate = 0.5  # Lose £1 for every £2 over threshold

        # England, Wales, Northern Ireland tax bands
        self.bands_england = [
            (0, 12570, 0.00, "Personal Allowance"),
            (12570, 50270, 0.20, "Basic Rate"),
            (50270, 125140, 0.40, "Higher Rate"),
            (125140, float('inf'), 0.45, "Additional Rate")
        ]

        # Scotland tax bands (different structure)
        self.bands_scotland = [
            (0, 12570, 0.00, "Personal Allowance"),
            (12570, 14876, 0.19, "Starter Rate"),
            (14876, 26561, 0.20, "Basic Rate"),
            (26561, 43662, 0.21, "Intermediate Rate"),
            (43662, 75000, 0.42, "Higher Rate"),
            (75000, 125140, 0.45, "Advanced Rate"),
            (125140, float('inf'), 0.48, "Top Rate")
        ]

        # Savings allowances
        self.savings_allowance_basic = 1000
        self.savings_allowance_higher = 500
        self.savings_allowance_additional = 0

        # Starting rate for savings (only if non-savings income < £17,570)
        self.savings_starting_rate_band = 5000
        self.savings_starting_rate = 0.00

        # Dividend allowance (all taxpayers)
        self.dividend_allowance = 500

        # Dividend tax rates
        self.dividend_basic_rate = 0.0875
        self.dividend_higher_rate = 0.3375
        self.dividend_additional_rate = 0.3935

        # Marriage Allowance
        self.marriage_allowance_transfer = 1260  # 10% of Personal Allowance

        # High Income Child Benefit Charge thresholds
        self.hicbc_threshold = 60000
        self.hicbc_full_charge = 80000
        self.child_benefit_eldest = 25.60  # per week
        self.child_benefit_additional = 16.95  # per week per child

    def _validate_inputs(
        self,
        employment_income: float,
        self_employment_income: float,
        pension_income: float,
        savings_income: float,
        dividend_income: float,
        region: str,
        marriage_allowance_received: float,
        number_of_children: int
    ) -> None:
        """Validate all inputs."""

        if employment_income < 0:
            raise ValueError("Employment income cannot be negative")

        if self_employment_income < 0:
            raise ValueError("Self-employment income cannot be negative")

        if pension_income < 0:
            raise ValueError("Pension income cannot be negative")

        if savings_income < 0:
            raise ValueError("Savings income cannot be negative")

        if dividend_income < 0:
            raise ValueError("Dividend income cannot be negative")

        valid_regions = ["england", "wales", "northern_ireland", "scotland"]
        if region.lower() not in valid_regions:
            raise ValueError(f"Region must be one of: {', '.join(valid_regions)}")

        if marriage_allowance_received < 0 or marriage_allowance_received > self.marriage_allowance_transfer:
            raise ValueError(f"Marriage Allowance transfer must be between 0 and £{self.marriage_allowance_transfer}")

        if number_of_children < 0:
            raise ValueError("Number of children cannot be negative")

    def _calculate_personal_allowance(
        self,
        total_income: float,
        marriage_allowance_received: float
    ) -> Dict[str, float]:
        """
        Calculate Personal Allowance with taper.

        Personal Allowance reduced by £1 for every £2 over £100,000.
        Fully eliminated at £125,140.
        """

        # Base Personal Allowance
        base_allowance = self.personal_allowance_full

        # Add Marriage Allowance if received
        allowance_before_taper = base_allowance + marriage_allowance_received

        # Apply taper if income over £100k
        if total_income > self.personal_allowance_taper_threshold:
            excess = total_income - self.personal_allowance_taper_threshold
            taper_reduction = excess * self.personal_allowance_taper_rate
            allowance_after_taper = max(0, allowance_before_taper - taper_reduction)
        else:
            allowance_after_taper = allowance_before_taper
            taper_reduction = 0

        return {
            "base_personal_allowance": base_allowance,
            "marriage_allowance_received": marriage_allowance_received,
            "allowance_before_taper": allowance_before_taper,
            "taper_reduction": round(taper_reduction, 2),
            "allowance_after_taper": round(allowance_after_taper, 2)
        }

    def _calculate_tax_on_non_savings_income(
        self,
        non_savings_income: float,
        personal_allowance: float,
        region: str
    ) -> Dict[str, Any]:
        """
        Calculate tax on non-savings income (employment, self-employment, pension).

        Uses regional tax bands.
        """

        # Choose appropriate tax bands
        if region.lower() == "scotland":
            bands = self.bands_scotland
            region_name = "Scotland"
        else:
            bands = self.bands_england
            region_name = "England/Wales/Northern Ireland"

        # Taxable income after Personal Allowance
        taxable_income = max(0, non_savings_income - personal_allowance)

        # Calculate tax by band
        tax_by_band = []
        total_tax = 0
        income_remaining = taxable_income

        # Sort bands by lower threshold (skip PA band as already deducted)
        relevant_bands = [(lower, upper, rate, name) for lower, upper, rate, name in bands if rate > 0]

        for lower, upper, rate, band_name in relevant_bands:
            # Adjust lower threshold for Personal Allowance already deducted
            adjusted_lower = max(0, lower - personal_allowance)
            adjusted_upper = upper - personal_allowance if upper != float('inf') else float('inf')

            # Calculate taxable amount in this band
            if taxable_income > adjusted_lower:
                if adjusted_upper == float('inf'):
                    amount_in_band = max(0, taxable_income - adjusted_lower)
                else:
                    amount_in_band = min(taxable_income, adjusted_upper) - adjusted_lower

                tax_in_band = amount_in_band * rate

                if amount_in_band > 0:
                    tax_by_band.append({
                        "band": band_name,
                        "rate": rate * 100,
                        "income_in_band": round(amount_in_band, 2),
                        "tax": round(tax_in_band, 2)
                    })

                    total_tax += tax_in_band

        # Calculate effective and marginal rates
        effective_rate = (total_tax / non_savings_income * 100) if non_savings_income > 0 else 0

        # Marginal rate (top band rate)
        if tax_by_band:
            marginal_rate = tax_by_band[-1]["rate"]
        else:
            marginal_rate = 0

        return {
            "region": region_name,
            "non_savings_income": round(non_savings_income, 2),
            "personal_allowance_used": round(min(personal_allowance, non_savings_income), 2),
            "taxable_income": round(taxable_income, 2),
            "tax_by_band": tax_by_band,
            "total_tax": round(total_tax, 2),
            "effective_rate": round(effective_rate, 2),
            "marginal_rate": marginal_rate
        }

    def _calculate_tax_on_savings(
        self,
        savings_income: float,
        non_savings_income: float,
        personal_allowance: float,
        marginal_rate_on_non_savings: float
    ) -> Dict[str, Any]:
        """
        Calculate tax on savings income.

        Personal Savings Allowance:
        - Basic rate taxpayers: £1,000
        - Higher rate taxpayers: £500
        - Additional rate taxpayers: £0

        Starting rate for savings (£5,000 at 0%) if non-savings income < £17,570
        """

        if savings_income == 0:
            return {
                "savings_income": 0,
                "savings_allowance": 0,
                "starting_rate_for_savings": 0,
                "taxable_savings": 0,
                "tax_on_savings": 0
            }

        # Determine Personal Savings Allowance based on marginal rate
        if marginal_rate_on_non_savings <= 20:
            psa = self.savings_allowance_basic
        elif marginal_rate_on_non_savings <= 40:
            psa = self.savings_allowance_higher
        else:
            psa = self.savings_allowance_additional

        # Starting rate for savings (if non-savings income < £17,570)
        starting_rate_threshold = personal_allowance + self.savings_starting_rate_band
        if non_savings_income < starting_rate_threshold:
            starting_rate_available = starting_rate_threshold - non_savings_income
            starting_rate_used = min(savings_income, starting_rate_available)
        else:
            starting_rate_used = 0

        # Apply Personal Savings Allowance
        savings_after_starting_rate = savings_income - starting_rate_used
        psa_used = min(savings_after_starting_rate, psa)

        # Taxable savings
        taxable_savings = max(0, savings_after_starting_rate - psa_used)

        # Tax on taxable savings (at marginal rate)
        if marginal_rate_on_non_savings <= 20:
            tax_rate = 0.20
        elif marginal_rate_on_non_savings <= 40:
            tax_rate = 0.40
        else:
            tax_rate = 0.45

        tax_on_savings = taxable_savings * tax_rate

        return {
            "savings_income": round(savings_income, 2),
            "starting_rate_for_savings_used": round(starting_rate_used, 2),
            "personal_savings_allowance": psa,
            "personal_savings_allowance_used": round(psa_used, 2),
            "taxable_savings": round(taxable_savings, 2),
            "tax_rate": tax_rate * 100,
            "tax_on_savings": round(tax_on_savings, 2)
        }

    def _calculate_tax_on_dividends(
        self,
        dividend_income: float,
        marginal_rate_on_non_savings: float
    ) -> Dict[str, Any]:
        """
        Calculate tax on dividend income.

        Dividend Allowance: £500 (2024/25)

        Dividend tax rates:
        - Basic rate: 8.75%
        - Higher rate: 33.75%
        - Additional rate: 39.35%
        """

        if dividend_income == 0:
            return {
                "dividend_income": 0,
                "dividend_allowance": self.dividend_allowance,
                "taxable_dividends": 0,
                "tax_on_dividends": 0
            }

        # Apply Dividend Allowance
        dividend_allowance_used = min(dividend_income, self.dividend_allowance)
        taxable_dividends = max(0, dividend_income - dividend_allowance_used)

        # Determine dividend tax rate based on marginal rate
        if marginal_rate_on_non_savings <= 20:
            dividend_rate = self.dividend_basic_rate
        elif marginal_rate_on_non_savings <= 40:
            dividend_rate = self.dividend_higher_rate
        else:
            dividend_rate = self.dividend_additional_rate

        tax_on_dividends = taxable_dividends * dividend_rate

        return {
            "dividend_income": round(dividend_income, 2),
            "dividend_allowance": self.dividend_allowance,
            "dividend_allowance_used": round(dividend_allowance_used, 2),
            "taxable_dividends": round(taxable_dividends, 2),
            "tax_rate": round(dividend_rate * 100, 2),
            "tax_on_dividends": round(tax_on_dividends, 2)
        }

    def _calculate_high_income_child_benefit_charge(
        self,
        total_income: float,
        number_of_children: int
    ) -> Dict[str, Any]:
        """
        Calculate High Income Child Benefit Charge.

        Charge applies if adjusted net income > £60,000
        Full charge (100%) at £80,000+
        Gradual taper between £60k-£80k
        """

        if number_of_children == 0 or total_income < self.hicbc_threshold:
            return {
                "applies": False,
                "child_benefit_received": 0,
                "charge_rate": 0,
                "hicbc_charge": 0
            }

        # Calculate annual Child Benefit
        eldest_benefit = self.child_benefit_eldest * 52
        additional_children_benefit = self.child_benefit_additional * 52 * max(0, number_of_children - 1)
        total_child_benefit = eldest_benefit + additional_children_benefit

        # Calculate charge rate
        if total_income >= self.hicbc_full_charge:
            charge_rate = 1.0  # 100%
        else:
            excess = total_income - self.hicbc_threshold
            charge_rate = excess / (self.hicbc_full_charge - self.hicbc_threshold)

        hicbc_charge = total_child_benefit * charge_rate

        return {
            "applies": True,
            "number_of_children": number_of_children,
            "child_benefit_received": round(total_child_benefit, 2),
            "charge_rate": round(charge_rate * 100, 2),
            "hicbc_charge": round(hicbc_charge, 2),
            "net_child_benefit": round(total_child_benefit - hicbc_charge, 2)
        }

    def calculate_income_tax(
        self,
        employment_income: float = 0,
        self_employment_income: float = 0,
        pension_income: float = 0,
        savings_income: float = 0,
        dividend_income: float = 0,
        region: str = "england",
        marriage_allowance_received: float = 0,
        number_of_children: int = 0
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive UK income tax for 2024/25 tax year.

        Returns dict with all calculations and breakdown.
        """

        # Validate inputs
        self._validate_inputs(
            employment_income, self_employment_income, pension_income,
            savings_income, dividend_income, region,
            marriage_allowance_received, number_of_children
        )

        # Total income components
        non_savings_income = employment_income + self_employment_income + pension_income
        total_income = non_savings_income + savings_income + dividend_income

        # Calculate Personal Allowance
        pa = self._calculate_personal_allowance(total_income, marriage_allowance_received)

        # Calculate tax on non-savings income
        non_savings_tax = self._calculate_tax_on_non_savings_income(
            non_savings_income,
            pa["allowance_after_taper"],
            region
        )

        # Calculate tax on savings
        savings_tax = self._calculate_tax_on_savings(
            savings_income,
            non_savings_income,
            pa["allowance_after_taper"],
            non_savings_tax["marginal_rate"]
        )

        # Calculate tax on dividends
        dividend_tax = self._calculate_tax_on_dividends(
            dividend_income,
            non_savings_tax["marginal_rate"]
        )

        # Calculate High Income Child Benefit Charge
        hicbc = self._calculate_high_income_child_benefit_charge(
            total_income,
            number_of_children
        )

        # Total tax liability
        total_tax = (
            non_savings_tax["total_tax"] +
            savings_tax["tax_on_savings"] +
            dividend_tax["tax_on_dividends"] +
            hicbc.get("hicbc_charge", 0)
        )

        # After-tax income
        after_tax_income = total_income - total_tax

        # Effective tax rate
        effective_rate = (total_tax / total_income * 100) if total_income > 0 else 0

        # Compile results
        result = {
            "calculation_date": datetime.now().isoformat(),
            "tax_year": self.tax_year,
            "inputs": {
                "employment_income": round(employment_income, 2),
                "self_employment_income": round(self_employment_income, 2),
                "pension_income": round(pension_income, 2),
                "savings_income": round(savings_income, 2),
                "dividend_income": round(dividend_income, 2),
                "region": region,
                "marriage_allowance_received": round(marriage_allowance_received, 2),
                "number_of_children": number_of_children
            },
            "income_summary": {
                "non_savings_income": round(non_savings_income, 2),
                "savings_income": round(savings_income, 2),
                "dividend_income": round(dividend_income, 2),
                "total_gross_income": round(total_income, 2)
            },
            "personal_allowance": pa,
            "non_savings_income_tax": non_savings_tax,
            "savings_income_tax": savings_tax,
            "dividend_income_tax": dividend_tax,
            "high_income_child_benefit_charge": hicbc,
            "total_tax_summary": {
                "income_tax_on_non_savings": round(non_savings_tax["total_tax"], 2),
                "income_tax_on_savings": round(savings_tax["tax_on_savings"], 2),
                "income_tax_on_dividends": round(dividend_tax["tax_on_dividends"], 2),
                "high_income_child_benefit_charge": round(hicbc.get("hicbc_charge", 0), 2),
                "total_income_tax": round(total_tax, 2),
                "effective_tax_rate": round(effective_rate, 2),
                "marginal_tax_rate": non_savings_tax["marginal_rate"]
            },
            "after_tax_income": round(after_tax_income, 2)
        }

        return result


def main():
    """Command-line interface for UK income tax calculator."""

    parser = argparse.ArgumentParser(
        description="Calculate UK income tax for 2024/25 tax year"
    )

    # Income inputs
    parser.add_argument("--employment-income", type=float, default=0,
                       help="Employment income (£)")
    parser.add_argument("--self-employment-income", type=float, default=0,
                       help="Self-employment income (£)")
    parser.add_argument("--pension-income", type=float, default=0,
                       help="Pension income (£)")
    parser.add_argument("--savings-income", type=float, default=0,
                       help="Savings interest income (£)")
    parser.add_argument("--dividend-income", type=float, default=0,
                       help="Dividend income (£)")

    # Region
    parser.add_argument("--region", type=str, default="england",
                       choices=["england", "wales", "northern_ireland", "scotland"],
                       help="Region (affects tax bands)")

    # Optional
    parser.add_argument("--marriage-allowance-received", type=float, default=0,
                       help="Marriage Allowance received from spouse (max £1,260)")
    parser.add_argument("--number-of-children", type=int, default=0,
                       help="Number of children (for HICBC calculation)")

    # Output
    parser.add_argument("--output", type=str, default="tax_calculation.json",
                       help="Output JSON file path")

    args = parser.parse_args()

    # Create calculator
    calc = UKIncomeTaxCalculator()

    try:
        # Calculate
        result = calc.calculate_income_tax(
            employment_income=args.employment_income,
            self_employment_income=args.self_employment_income,
            pension_income=args.pension_income,
            savings_income=args.savings_income,
            dividend_income=args.dividend_income,
            region=args.region,
            marriage_allowance_received=args.marriage_allowance_received,
            number_of_children=args.number_of_children
        )

        # Write output
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)

        print(f"UK income tax calculation complete. Results written to {args.output}")
        print(f"\n{'='*60}")
        print(f"TAX YEAR {result['tax_year']} - {result['non_savings_income_tax']['region']}")
        print(f"{'='*60}")
        print(f"\nTotal Gross Income: £{result['income_summary']['total_gross_income']:,.2f}")
        print(f"Personal Allowance: £{result['personal_allowance']['allowance_after_taper']:,.2f}")
        print(f"\nTotal Income Tax: £{result['total_tax_summary']['total_income_tax']:,.2f}")
        print(f"Effective Tax Rate: {result['total_tax_summary']['effective_tax_rate']:.2f}%")
        print(f"Marginal Tax Rate: {result['total_tax_summary']['marginal_tax_rate']:.2f}%")
        print(f"\nAfter-Tax Income: £{result['after_tax_income']:,.2f}")

        if result['high_income_child_benefit_charge']['applies']:
            print(f"\n⚠ High Income Child Benefit Charge: £{result['high_income_child_benefit_charge']['hicbc_charge']:,.2f}")

        return 0

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
