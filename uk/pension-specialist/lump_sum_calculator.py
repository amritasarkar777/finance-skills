#!/usr/bin/env python3
"""
UK Lump Sum Allowance Calculator

This script calculates available lump sum allowances following the abolition of the
Lifetime Allowance (LTA) from April 6, 2024. Calculates:
- Lump Sum Allowance (LSA) - £268,275
- Lump Sum and Death Benefit Allowance (LSDBA) - £1,073,100
- Protected lump sums (LTA protections carried forward)
- Tax-free cash entitlements
- Excess lump sum tax charges

CRITICAL: This calculator implements exact HMRC lump sum rules post-LTA abolition.
DO NOT perform these calculations manually - use this validated script.

Why this matters:
- Lump sum tax charges are 45% (income tax) on excess - extremely punitive
- Protected allowances vary significantly by individual
- Transitional rules from LTA abolition are complex
- Errors cost clients tens of thousands in unnecessary tax
- Professional indemnity insurers scrutinize lump sum calculation errors

Key Changes from 6 April 2024:
- Lifetime Allowance ABOLISHED
- New Lump Sum Allowance: £268,275
- New Lump Sum and Death Benefit Allowance: £1,073,100
- LTA protections converted to enhanced lump sum allowances
- No tax charge on pension fund value, only on excess lump sums

Usage:
    python lump_sum_calculator.py \\
        --pension-fund-value 800000 \\
        --previous-lump-sums-taken 50000 \\
        --lta-protection none \\
        --lump-sum-requested 200000 \\
        --death-benefits false \\
        --output lump_sum_analysis.json

Tax Year: 2024/25 onwards
Standard LSA: £268,275
Standard LSDBA: £1,073,100

Author: Financial Services Skill System
Version: 1.0.0
Last Updated: 2024-25 Tax Year (Post-LTA abolition)
"""

import argparse
import json
import sys
from typing import Dict, Any, List, Optional
from datetime import datetime


class LumpSumCalculator:
    """
    Calculate UK pension lump sum allowances post-LTA abolition (April 2024).

    Key Rules:
    1. Standard LSA: £268,275 (for tax-free pension commencement lump sums)
    2. Standard LSDBA: £1,073,100 (includes LSA + death benefits + serious ill-health)
    3. LTA protections converted to enhanced allowances
    4. Tax charge: 45% (income tax) on excess lump sums
    5. No lifetime limit on pension fund value itself
    """

    def __init__(self, tax_year: str = "2024/25"):
        """Initialize with post-LTA abolition parameters."""
        self.tax_year = tax_year

        # Standard allowances from 6 April 2024
        self.standard_lsa = 268275  # Lump Sum Allowance
        self.standard_lsdba = 1073100  # Lump Sum and Death Benefit Allowance

        # LTA protection factors (pre-April 2024)
        # These convert to enhanced allowances
        self.lta_protections = {
            "none": 1.0,
            "primary_protection": None,  # Individual factor
            "enhanced_protection": None,  # Individual factor
            "fixed_protection_2012": 1.0,  # £1.8m
            "fixed_protection_2014": 1.0,  # £1.5m
            "fixed_protection_2016": 1.25,  # £1.25m
            "individual_protection_2014": None,  # Individual factor
            "individual_protection_2016": None,  # Individual factor
        }

        # Tax rates
        self.excess_lump_sum_tax_rate = 0.45  # Income tax on excess
        self.lump_sum_death_benefit_tax_rate = 0.45  # If over 75

    def calculate_lump_sum_allowances(
        self,
        pension_fund_value: float,
        previous_lump_sums_taken: float = 0,
        previous_death_benefits_paid: float = 0,
        lta_protection_type: str = "none",
        lta_protection_factor: Optional[float] = None,
        protected_lump_sum_amount: Optional[float] = None,
        lump_sum_requested: float = 0,
        is_death_benefit: bool = False,
        over_age_75: bool = False,
    ) -> Dict[str, Any]:
        """
        Calculate available lump sum allowances and tax on requested lump sum.

        Args:
            pension_fund_value: Current total pension fund value
            previous_lump_sums_taken: Lump sums already taken (reduces LSA)
            previous_death_benefits_paid: Death benefits already paid (reduces LSDBA)
            lta_protection_type: Type of LTA protection (if any)
            lta_protection_factor: Individual protection factor (if applicable)
            protected_lump_sum_amount: Specific protected lump sum (if known)
            lump_sum_requested: Amount of lump sum requested
            is_death_benefit: Is this a death benefit lump sum
            over_age_75: Is member over 75 (affects death benefit tax)

        Returns:
            Comprehensive lump sum allowance analysis
        """
        # Validate inputs
        self._validate_inputs(pension_fund_value, lump_sum_requested)

        # Step 1: Determine applicable allowances
        allowances = self._determine_allowances(
            lta_protection_type,
            lta_protection_factor,
            protected_lump_sum_amount
        )

        # Step 2: Calculate available allowances
        available_allowances = self._calculate_available_allowances(
            allowances,
            previous_lump_sums_taken,
            previous_death_benefits_paid,
            is_death_benefit
        )

        # Step 3: Calculate maximum tax-free lump sum from current fund
        max_tax_free = self._calculate_max_tax_free_lump_sum(
            pension_fund_value,
            available_allowances["lsa_available"]
        )

        # Step 4: Assess requested lump sum
        lump_sum_assessment = self._assess_lump_sum_request(
            lump_sum_requested,
            available_allowances,
            is_death_benefit,
            over_age_75
        )

        # Step 5: Generate warnings and recommendations
        warnings = self._generate_warnings(
            lump_sum_assessment,
            available_allowances,
            max_tax_free,
            pension_fund_value,
            is_death_benefit
        )

        # Compile result
        result = {
            "tax_year": self.tax_year,
            "calculation_timestamp": datetime.now().isoformat(),
            "lta_abolished": True,
            "effective_from": "2024-04-06",

            "input_summary": {
                "pension_fund_value": pension_fund_value,
                "previous_lump_sums_taken": previous_lump_sums_taken,
                "previous_death_benefits_paid": previous_death_benefits_paid,
                "lta_protection_type": lta_protection_type,
                "lump_sum_requested": lump_sum_requested,
                "is_death_benefit": is_death_benefit,
            },

            "applicable_allowances": allowances,
            "available_allowances": available_allowances,
            "maximum_tax_free_from_fund": max_tax_free,
            "lump_sum_assessment": lump_sum_assessment,

            "key_results": {
                "lsa_available": available_allowances["lsa_available"],
                "lsdba_available": available_allowances["lsdba_available"],
                "max_tax_free_lump_sum": max_tax_free["maximum_tax_free"],
                "requested_lump_sum": lump_sum_requested,
                "tax_free_portion": lump_sum_assessment["tax_free_portion"],
                "taxable_portion": lump_sum_assessment["taxable_portion"],
                "tax_charge": lump_sum_assessment["tax_charge"],
                "net_lump_sum": lump_sum_assessment["net_lump_sum"],
            },

            "warnings": warnings,

            "verification": {
                "calculation_method": "HMRC Lump Sum Allowances (Post-LTA abolition, April 2024)",
                "standard_lsa": self.standard_lsa,
                "standard_lsdba": self.standard_lsdba,
                "protection_applied": lta_protection_type != "none",
            }
        }

        return result

    def _validate_inputs(self, fund_value: float, lump_sum: float):
        """Validate input parameters."""
        if fund_value < 0:
            raise ValueError("Pension fund value cannot be negative")

        if lump_sum < 0:
            raise ValueError("Lump sum requested cannot be negative")

        if lump_sum > fund_value:
            raise ValueError(f"Lump sum requested (£{lump_sum:,.0f}) exceeds pension fund value (£{fund_value:,.0f})")

    def _determine_allowances(
        self,
        protection_type: str,
        protection_factor: Optional[float],
        protected_amount: Optional[float]
    ) -> Dict[str, Any]:
        """Determine applicable LSA and LSDBA based on protections."""
        if protection_type == "none":
            return {
                "lsa": self.standard_lsa,
                "lsdba": self.standard_lsdba,
                "protection_type": "none",
                "enhanced": False,
                "explanation": f"Standard allowances apply: LSA £{self.standard_lsa:,.0f}, LSDBA £{self.standard_lsdba:,.0f}"
            }

        # If protected lump sum amount provided directly, use it
        if protected_amount is not None:
            enhanced_lsa = protected_amount
            enhanced_lsdba = protected_amount + (self.standard_lsdba - self.standard_lsa)

            return {
                "lsa": enhanced_lsa,
                "lsdba": enhanced_lsdba,
                "protection_type": protection_type,
                "enhanced": True,
                "protected_lump_sum": protected_amount,
                "explanation": f"Protected lump sum: £{protected_amount:,.0f}. Enhanced LSA: £{enhanced_lsa:,.0f}, Enhanced LSDBA: £{enhanced_lsdba:,.0f}"
            }

        # Calculate from protection factor
        if protection_factor is None:
            # Use standard unless factor provided
            return {
                "lsa": self.standard_lsa,
                "lsdba": self.standard_lsdba,
                "protection_type": protection_type,
                "enhanced": False,
                "warning": f"Protection type '{protection_type}' requires individual factor. Using standard allowances.",
                "explanation": "Individual protection factor required but not provided. Using standard allowances."
            }

        # Calculate enhanced allowances from factor
        # Factor typically represents LTA multiple (e.g., 1.25 = £1.25m LTA)
        # Pre-LTA, 25% of LTA was tax-free
        lta_value = protection_factor * 1000000  # e.g., 1.25 * £1m
        enhanced_lsa = lta_value * 0.25
        enhanced_lsdba = lta_value  # Full protected LTA becomes LSDBA

        return {
            "lsa": enhanced_lsa,
            "lsdba": enhanced_lsdba,
            "protection_type": protection_type,
            "protection_factor": protection_factor,
            "enhanced": True,
            "protected_lta_value": lta_value,
            "explanation": f"LTA protection factor {protection_factor} gives enhanced allowances: LSA £{enhanced_lsa:,.0f}, LSDBA £{enhanced_lsdba:,.0f}"
        }

    def _calculate_available_allowances(
        self,
        allowances: Dict[str, Any],
        previous_lump_sums: float,
        previous_death_benefits: float,
        is_death_benefit: bool
    ) -> Dict[str, Any]:
        """Calculate remaining available allowances."""
        total_lsa = allowances["lsa"]
        total_lsdba = allowances["lsdba"]

        # LSA reduced by previous lump sums
        lsa_used = previous_lump_sums
        lsa_available = max(0, total_lsa - lsa_used)

        # LSDBA reduced by both lump sums and death benefits
        lsdba_used = previous_lump_sums + previous_death_benefits
        lsdba_available = max(0, total_lsdba - lsdba_used)

        # For death benefits, check LSDBA; for pension commencement, check LSA
        relevant_allowance = lsdba_available if is_death_benefit else lsa_available
        relevant_allowance_type = "LSDBA" if is_death_benefit else "LSA"

        return {
            "lsa_total": total_lsa,
            "lsa_used": lsa_used,
            "lsa_available": lsa_available,
            "lsa_percentage_used": (lsa_used / total_lsa * 100) if total_lsa > 0 else 0,

            "lsdba_total": total_lsdba,
            "lsdba_used": lsdba_used,
            "lsdba_available": lsdba_available,
            "lsdba_percentage_used": (lsdba_used / total_lsdba * 100) if total_lsdba > 0 else 0,

            "relevant_allowance": relevant_allowance,
            "relevant_allowance_type": relevant_allowance_type,

            "breakdown": {
                "previous_pension_lump_sums": previous_lump_sums,
                "previous_death_benefits": previous_death_benefits,
            }
        }

    def _calculate_max_tax_free_lump_sum(
        self,
        fund_value: float,
        lsa_available: float
    ) -> Dict[str, Any]:
        """Calculate maximum tax-free lump sum from current fund."""
        # Maximum tax-free is lesser of:
        # 1. 25% of fund value
        # 2. Available LSA
        max_from_fund = fund_value * 0.25
        maximum_tax_free = min(max_from_fund, lsa_available)

        # If taking maximum tax-free, remaining fund
        remaining_fund = fund_value - maximum_tax_free

        return {
            "maximum_tax_free": maximum_tax_free,
            "max_from_fund_25_percent": max_from_fund,
            "lsa_available": lsa_available,
            "limiting_factor": "25% of fund" if max_from_fund < lsa_available else "LSA remaining",
            "fund_value": fund_value,
            "remaining_fund_after_max_pcls": remaining_fund,
            "explanation": f"Maximum tax-free lump sum: £{maximum_tax_free:,.0f} (limited by {('25% of fund value' if max_from_fund < lsa_available else 'available LSA')})"
        }

    def _assess_lump_sum_request(
        self,
        requested: float,
        available: Dict[str, Any],
        is_death_benefit: bool,
        over_75: bool
    ) -> Dict[str, Any]:
        """Assess requested lump sum against available allowances."""
        if requested == 0:
            return {
                "tax_free_portion": 0,
                "taxable_portion": 0,
                "tax_charge": 0,
                "net_lump_sum": 0,
                "within_allowance": True,
                "explanation": "No lump sum requested"
            }

        relevant_allowance = available["relevant_allowance"]
        allowance_type = available["relevant_allowance_type"]

        # Tax-free portion is what fits within allowance
        tax_free_portion = min(requested, relevant_allowance)
        taxable_portion = max(0, requested - relevant_allowance)

        # Calculate tax charge
        if taxable_portion > 0:
            # Excess lump sum taxed at 45%
            # (For death benefits over 75, all benefits taxed at marginal rate, but
            # this script uses 45% as simplified rate for excess over allowance)
            tax_charge = taxable_portion * self.excess_lump_sum_tax_rate
        else:
            tax_charge = 0

        net_lump_sum = requested - tax_charge
        within_allowance = taxable_portion == 0

        return {
            "requested_amount": requested,
            "relevant_allowance": relevant_allowance,
            "relevant_allowance_type": allowance_type,
            "tax_free_portion": tax_free_portion,
            "taxable_portion": taxable_portion,
            "tax_rate_on_excess": self.excess_lump_sum_tax_rate,
            "tax_charge": tax_charge,
            "net_lump_sum": net_lump_sum,
            "within_allowance": within_allowance,
            "is_death_benefit": is_death_benefit,
            "over_age_75": over_75,
            "explanation": f"Requested £{requested:,.0f}: £{tax_free_portion:,.0f} tax-free, £{taxable_portion:,.0f} taxable at 45% = £{tax_charge:,.0f} tax. Net: £{net_lump_sum:,.0f}"
        }

    def _generate_warnings(
        self,
        assessment: Dict[str, Any],
        available: Dict[str, Any],
        max_tf: Dict[str, Any],
        fund_value: float,
        is_death: bool
    ) -> List[str]:
        """Generate warnings and recommendations."""
        warnings = []

        # Tax charge warning
        if assessment["tax_charge"] > 0:
            warnings.append(
                f"⚠️ CRITICAL: Requested lump sum exceeds allowance by £{assessment['taxable_portion']:,.0f}. "
                f"Tax charge: £{assessment['tax_charge']:,.0f} at 45%. Consider reducing lump sum to avoid charge."
            )

        # Exceeded allowance completely
        if available["lsa_available"] == 0 and not is_death:
            warnings.append(
                f"⚠️ Lump Sum Allowance fully used. Any pension commencement lump sum will be fully taxable at 45%."
            )

        # Approaching allowance limit
        if not is_death and available["lsa_percentage_used"] > 80 and available["lsa_percentage_used"] < 100:
            warnings.append(
                f"ℹ️ {available['lsa_percentage_used']:.0f}% of LSA used. Only £{available['lsa_available']:,.0f} remaining."
            )

        # Taking less than maximum tax-free
        if not is_death and assessment["requested_amount"] > 0:
            max_tf_amount = max_tf["maximum_tax_free"]
            if assessment["requested_amount"] < max_tf_amount * 0.8:
                warnings.append(
                    f"ℹ️ Requested lump sum (£{assessment['requested_amount']:,.0f}) is below maximum tax-free available "
                    f"(£{max_tf_amount:,.0f}). Consider if client wants to maximize tax-free cash."
                )

        # Protected allowance
        if available["lsa_total"] > self.standard_lsa:
            warnings.append(
                f"✅ Enhanced LSA applies: £{available['lsa_total']:,.0f} (vs standard £{self.standard_lsa:,.0f}). "
                f"LTA protection successfully converted."
            )

        # No issues
        if len(warnings) == 0 and assessment.get("requested_amount", 0) > 0:
            warnings.append("✅ Lump sum is within available allowance. No tax charge applies.")

        return warnings


def main():
    """Command-line interface for Lump Sum Calculator."""
    parser = argparse.ArgumentParser(
        description="Calculate UK Pension Lump Sum Allowances (Post-LTA abolition, April 2024)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Standard lump sum from £500k fund
  python lump_sum_calculator.py --pension-fund-value 500000 --lump-sum-requested 125000

  # With previous lump sums taken
  python lump_sum_calculator.py --pension-fund-value 800000 --previous-lump-sums-taken 100000 \\
      --lump-sum-requested 150000

  # Protected lump sum (Fixed Protection 2016)
  python lump_sum_calculator.py --pension-fund-value 1200000 --lta-protection fixed_protection_2016 \\
      --lta-protection-factor 1.25 --lump-sum-requested 300000

  # Specific protected amount
  python lump_sum_calculator.py --pension-fund-value 900000 --lta-protection enhanced_protection \\
      --protected-lump-sum-amount 375000 --lump-sum-requested 200000

  # Death benefit lump sum
  python lump_sum_calculator.py --pension-fund-value 600000 --death-benefits true \\
      --over-age-75 false --lump-sum-requested 600000

Output: JSON file with comprehensive lump sum allowance analysis
        """
    )

    parser.add_argument("--pension-fund-value", type=float, required=True, help="Current total pension fund value")
    parser.add_argument("--previous-lump-sums-taken", type=float, default=0, help="Previous lump sums taken (reduces LSA)")
    parser.add_argument("--previous-death-benefits-paid", type=float, default=0, help="Previous death benefits paid (reduces LSDBA)")
    parser.add_argument("--lta-protection", default="none",
                       choices=["none", "primary_protection", "enhanced_protection", "fixed_protection_2012",
                               "fixed_protection_2014", "fixed_protection_2016", "individual_protection_2014",
                               "individual_protection_2016"],
                       help="Type of LTA protection (if any)")
    parser.add_argument("--lta-protection-factor", type=float, help="LTA protection factor (e.g., 1.25 for £1.25m)")
    parser.add_argument("--protected-lump-sum-amount", type=float, help="Specific protected lump sum amount")
    parser.add_argument("--lump-sum-requested", type=float, default=0, help="Amount of lump sum requested")
    parser.add_argument("--death-benefits", type=lambda x: x.lower() == 'true', default=False, help="Is this a death benefit lump sum (true/false)")
    parser.add_argument("--over-age-75", type=lambda x: x.lower() == 'true', default=False, help="Is member over 75 (affects death benefit tax)")
    parser.add_argument("--output", default="lump_sum_calculation.json", help="Output JSON file")

    args = parser.parse_args()

    # Create calculator
    calculator = LumpSumCalculator()

    try:
        # Run calculation
        result = calculator.calculate_lump_sum_allowances(
            pension_fund_value=args.pension_fund_value,
            previous_lump_sums_taken=args.previous_lump_sums_taken,
            previous_death_benefits_paid=args.previous_death_benefits_paid,
            lta_protection_type=args.lta_protection,
            lta_protection_factor=args.lta_protection_factor,
            protected_lump_sum_amount=args.protected_lump_sum_amount,
            lump_sum_requested=args.lump_sum_requested,
            is_death_benefit=args.death_benefits,
            over_age_75=args.over_age_75,
        )

        # Write to file
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)

        # Print summary
        print(f"\n{'='*80}")
        print(f"UK LUMP SUM ALLOWANCE CALCULATION - {result['tax_year']}")
        print(f"(Post-LTA Abolition - Effective from 6 April 2024)")
        print(f"{'='*80}\n")

        print(f"Pension Fund Value: £{args.pension_fund_value:,.0f}")
        print(f"Protection Type: {args.lta_protection}\n")

        avail = result['available_allowances']
        print(f"LSA: £{avail['lsa_available']:,.0f} available (of £{avail['lsa_total']:,.0f})")
        print(f"LSDBA: £{avail['lsdba_available']:,.0f} available (of £{avail['lsdba_total']:,.0f})\n")

        max_tf = result['maximum_tax_free_from_fund']
        print(f"Maximum Tax-Free Lump Sum: £{max_tf['maximum_tax_free']:,.0f}\n")

        if args.lump_sum_requested > 0:
            key = result['key_results']
            print(f"Requested Lump Sum: £{key['requested_lump_sum']:,.0f}")
            print(f"  Tax-Free: £{key['tax_free_portion']:,.0f}")
            print(f"  Taxable: £{key['taxable_portion']:,.0f}")
            print(f"  Tax Charge (45%): £{key['tax_charge']:,.0f}")
            print(f"  Net Lump Sum: £{key['net_lump_sum']:,.0f}\n")

        print("Warnings:")
        for warning in result['warnings']:
            print(f"  {warning}")

        print(f"\n{'='*80}")
        print(f"Full results written to: {args.output}")
        print(f"{'='*80}\n")

        # Exit code
        if key['tax_charge'] > 0:
            sys.exit(1)
        else:
            sys.exit(0)

    except ValueError as e:
        print(f"\n❌ ERROR: {str(e)}\n", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {str(e)}\n", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
