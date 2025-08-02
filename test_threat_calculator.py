#!/usr/bin/env python3
"""
Simple test for threat calculation logic
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.threat_calculator import ThreatCalculator
from app.schemas.schemas import AnomalyAttributeCreate


def test_threat_calculator():
    """Tests various threat calculation scenarios"""
    
    print(" Testing ODME Threat Calculator")
    print("=" * 50)
    
    # Test 1: Simple Elemental
    test_case_1 = {
        "category": "Elemental",
        "attributes": [
            AnomalyAttributeCreate(key="origin", value="Slavic"),
            AnomalyAttributeCreate(key="entity", value="WaterSpirit"),
            AnomalyAttributeCreate(key="aggressiveness", value="high")
        ]
    }
    
    threat_1 = ThreatCalculator.calculate_threat_level(
        test_case_1["category"], test_case_1["attributes"]
    )
    
    print(f"Test 1 - Elemental with high aggressiveness:")
    print(f"  Category: {test_case_1['category']}")
    print(f"  Attributes: {[f'{a.key}={a.value}' for a in test_case_1['attributes']]}")
    print(f"  Threat Level: {threat_1}")
    print()
    
    # Test 2: Dangerous Demon
    test_case_2 = {
        "category": "Demon",
        "attributes": [
            AnomalyAttributeCreate(key="origin", value="Slavic"),
            AnomalyAttributeCreate(key="aggressiveness", value="extreme"),
            AnomalyAttributeCreate(key="intelligence", value="genius")
        ]
    }
    
    threat_2 = ThreatCalculator.calculate_threat_level(
        test_case_2["category"], test_case_2["attributes"]
    )
    
    print(f"Test 2 - Demon with extreme aggressiveness and genius intelligence:")
    print(f"  Category: {test_case_2['category']}")
    print(f"  Attributes: {[f'{a.key}={a.value}' for a in test_case_2['attributes']]}")
    print(f"  Threat Level: {threat_2}")
    print()
    
    # Test 3: Safe Ghost
    test_case_3 = {
        "category": "Ghost",
        "attributes": [
            AnomalyAttributeCreate(key="aggressiveness", value="low"),
            AnomalyAttributeCreate(key="size", value="small")
        ]
    }
    
    threat_3 = ThreatCalculator.calculate_threat_level(
        test_case_3["category"], test_case_3["attributes"]
    )
    
    print(f"Test 3 - Ghost with low aggressiveness and small size:")
    print(f"  Category: {test_case_3['category']}")
    print(f"  Attributes: {[f'{a.key}={a.value}' for a in test_case_3['attributes']]}")
    print(f"  Threat Level: {threat_3}")
    print()
    
    # Test 4: Unknown category
    test_case_4 = {
        "category": "UnknownEntity",
        "attributes": [
            AnomalyAttributeCreate(key="aggressiveness", value="medium")
        ]
    }
    
    threat_4 = ThreatCalculator.calculate_threat_level(
        test_case_4["category"], test_case_4["attributes"]
    )
    
    print(f"Test 4 - Unknown category:")
    print(f"  Category: {test_case_4['category']}")
    print(f"  Attributes: {[f'{a.key}={a.value}' for a in test_case_4['attributes']]}")
    print(f"  Threat Level: {threat_4}")
    print()
    
    print(" Testing compl")
    
    # Check that threats are within reasonable limits
    assert 0 <= threat_1 <= 100, f"Threat 1 out of range: {threat_1}"
    assert 0 <= threat_2 <= 100, f"Threat 2 out of range: {threat_2}"
    assert 0 <= threat_3 <= 100, f"Threat 3 out of range: {threat_3}"
    assert 0 <= threat_4 <= 100, f"Threat 4 out of range: {threat_4}"
    
    print(" All tests passed")


if __name__ == "__main__":
    test_threat_calculator() 